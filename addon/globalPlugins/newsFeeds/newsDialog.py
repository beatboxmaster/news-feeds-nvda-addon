# News Feeds add-on for NVDA
# The main window.

import threading

import wx

import addonHandler
import gui
from gui import guiHelper
import ui

from . import feeds
from . import sources

addonHandler.initTranslation()

# How long a story must stay selected before its full article is downloaded.
ARTICLE_DELAY_MS = 600
# Key of the top stories branch when remembering which branches are expanded.
TOP_STORIES_KEY = "\0topStories"


class NewsDialog(wx.Dialog):

	_instance = None
	# The feeds fetched last time, kept so that the window can reopen without refreshing.
	_results = None

	@classmethod
	def open(cls):
		if cls._instance:
			cls._instance.Raise()
			cls._instance.tree.SetFocus()
			return
		gui.mainFrame.prePopup()
		dialog = cls(gui.mainFrame)
		dialog.Show()
		dialog.Raise()
		gui.mainFrame.postPopup()

	@classmethod
	def clearResults(cls):
		"""Forgets the fetched feeds, for instance after the choice of sources changed."""
		cls._results = None
		if cls._instance:
			cls._instance.refresh()

	def __init__(self, parent):
		super().__init__(
			parent,
			# Translators: The title of the main window of the add-on.
			title=_("News Feeds"),
			style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER | wx.MAXIMIZE_BOX,
		)
		type(self)._instance = self
		self._building = False
		self._refreshing = False
		self._filterWords = []
		self._story = None
		self._articleTimer = None

		mainSizer = wx.BoxSizer(wx.VERTICAL)
		sizer = wx.BoxSizer(wx.VERTICAL)

		# Translators: The label of the tree of news sources and stories.
		treeLabel = wx.StaticText(self, label=_("&Sources and stories:"))
		sizer.Add(treeLabel)
		self.tree = wx.TreeCtrl(
			self,
			size=self.FromDIP(wx.Size(700, 250)),
			style=wx.TR_HAS_BUTTONS | wx.TR_HIDE_ROOT | wx.TR_LINES_AT_ROOT | wx.TR_SINGLE,
		)
		self.tree.Bind(wx.EVT_TREE_SEL_CHANGED, self.onSelectionChanged)
		self.tree.Bind(wx.EVT_TREE_ITEM_ACTIVATED, self.onItemActivated)
		sizer.Add(self.tree, proportion=1, flag=wx.EXPAND)
		sizer.AddSpacer(guiHelper.SPACE_BETWEEN_VERTICAL_DIALOG_ITEMS)

		# Translators: The label of the read-only field containing the text of the selected story.
		textLabel = wx.StaticText(self, label=_("S&tory:"))
		sizer.Add(textLabel)
		self.text = wx.TextCtrl(
			self,
			size=self.FromDIP(wx.Size(700, 250)),
			style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_RICH2,
		)
		sizer.Add(self.text, proportion=1, flag=wx.EXPAND)
		sizer.AddSpacer(guiHelper.SPACE_BETWEEN_VERTICAL_DIALOG_ITEMS)

		buttonSizer = wx.BoxSizer(wx.HORIZONTAL)
		# Translators: The label of the button that empties the story field.
		self.clearButton = wx.Button(self, label=_("C&lear"))
		self.clearButton.Bind(wx.EVT_BUTTON, self.onClear)
		buttonSizer.Add(self.clearButton)
		buttonSizer.AddSpacer(guiHelper.SPACE_BETWEEN_BUTTONS_HORIZONTAL)
		# Translators: The label of the button that closes the window.
		self.closeButton = wx.Button(self, wx.ID_CLOSE, label=_("&Close"))
		self.closeButton.Bind(wx.EVT_BUTTON, lambda evt: self.Close())
		buttonSizer.Add(self.closeButton)
		sizer.Add(buttonSizer)
		sizer.AddSpacer(guiHelper.SPACE_BETWEEN_VERTICAL_DIALOG_ITEMS)

		searchSizer = wx.BoxSizer(wx.HORIZONTAL)
		# Translators: The label of the field used to search the stories for a keyword.
		searchLabel = wx.StaticText(self, label=_("&Search stories (press Enter to search):"))
		searchSizer.Add(searchLabel, flag=wx.ALIGN_CENTER_VERTICAL)
		searchSizer.AddSpacer(guiHelper.SPACE_BETWEEN_ASSOCIATED_CONTROL_HORIZONTAL)
		self.searchEdit = wx.TextCtrl(self, style=wx.TE_PROCESS_ENTER)
		self.searchEdit.Bind(wx.EVT_TEXT_ENTER, self.onSearch)
		searchSizer.Add(self.searchEdit, proportion=1)
		searchSizer.AddSpacer(guiHelper.SPACE_BETWEEN_BUTTONS_HORIZONTAL)
		# Translators: The label of the button that downloads the feeds again.
		self.refreshButton = wx.Button(self, label=_("&Refresh"))
		self.refreshButton.Bind(wx.EVT_BUTTON, lambda evt: self.refresh())
		searchSizer.Add(self.refreshButton)
		sizer.Add(searchSizer, flag=wx.EXPAND)

		mainSizer.Add(sizer, proportion=1, flag=wx.EXPAND | wx.ALL, border=guiHelper.BORDER_FOR_DIALOGS)
		self.SetSizer(mainSizer)
		mainSizer.Fit(self)
		self.SetEscapeId(wx.ID_CLOSE)
		self.Bind(wx.EVT_CLOSE, self.onClose)
		self.CentreOnScreen()

		cls = type(self)
		if cls._results is None or sources.getSetting("refreshOnOpen"):
			# Translators: Shown in the tree while the feeds are being downloaded.
			self._showPlaceholder(_("Loading the news, please wait..."))
			self.refresh()
		else:
			self.buildTree()
		self.tree.SetFocus()

	def onClose(self, evt):
		if self._articleTimer:
			self._articleTimer.Stop()
		# The tree reports selection changes while it is being destroyed.
		self._building = True
		type(self)._instance = None
		self.Destroy()

	# Tree

	def _showPlaceholder(self, label):
		self._building = True
		try:
			self.tree.DeleteAllItems()
			root = self.tree.AddRoot("")
			item = self.tree.AppendItem(root, label)
			self.tree.SelectItem(item)
		finally:
			self._building = False

	def _expandedKeys(self):
		keys = set()
		root = self.tree.GetRootItem()
		if not root.IsOk():
			return keys
		branch, cookie = self.tree.GetFirstChild(root)
		while branch.IsOk():
			data = self.tree.GetItemData(branch)
			if isinstance(data, dict) and self.tree.IsExpanded(branch):
				keys.add(data["key"])
			branch, cookie = self.tree.GetNextChild(root, cookie)
		return keys

	def buildTree(self):
		"""Fills the tree from the fetched feeds, applying the search filter if there is one."""
		results = type(self)._results or []
		words = self._filterWords
		expanded = self._expandedKeys()
		top = feeds.topStories(results, sources.getSetting("topStories"))
		# Translators: The name of the tree branch containing the top stories of all sources.
		sections = [(TOP_STORIES_KEY, _("Top stories"), top, None)]
		sections.extend((result.name, result.name, result.stories, result.error) for result in results)
		self._building = True
		self.tree.Freeze()
		try:
			self.tree.DeleteAllItems()
			root = self.tree.AddRoot("")
			first = None
			for key, name, stories, error in sections:
				if words:
					stories = [story for story in stories if story.matches(words)]
					if not stories:
						continue
				if error and not stories:
					# Translators: The label of a news source whose feed could not be downloaded.
					label = _("{name} (unavailable)").format(name=name)
				else:
					# Translators: The label of a news source in the tree, with its number of stories.
					label = _("{name} ({count})").format(name=name, count=len(stories))
				branch = self.tree.AppendItem(root, label)
				self.tree.SetItemData(branch, {"key": key, "error": error})
				for story in stories:
					if key == TOP_STORIES_KEY:
						# Translators: The label of a story in the top stories branch.
						title = _("{title}, {source}").format(title=story.title, source=story.source)
					else:
						title = story.title
					self.tree.SetItemData(self.tree.AppendItem(branch, title), story)
				if stories and (words or key in expanded):
					self.tree.Expand(branch)
				if first is None:
					first = branch
			if first is None:
				# Translators: Shown in the tree when a search finds nothing.
				first = self.tree.AppendItem(root, _("No stories found"))
			self.tree.SelectItem(first)
		finally:
			self.tree.Thaw()
			self._building = False

	def onSelectionChanged(self, evt):
		if self._building:
			return
		item = evt.GetItem()
		data = self.tree.GetItemData(item) if item.IsOk() else None
		if isinstance(data, feeds.Story):
			self.showStory(data)
			return
		self._setStory(None)
		if isinstance(data, dict) and data["error"]:
			# Translators: Shown in the story field when the feed of the selected source failed to download.
			self.text.SetValue(_("This feed could not be loaded: {error}").format(error=data["error"]))
		else:
			self.text.Clear()

	def onItemActivated(self, evt):
		item = evt.GetItem()
		if isinstance(self.tree.GetItemData(item), feeds.Story):
			self.text.SetFocus()
		elif self.tree.ItemHasChildren(item):
			self.tree.Toggle(item)

	# Story

	def _setStory(self, story):
		self._story = story
		if self._articleTimer:
			self._articleTimer.Stop()
			self._articleTimer = None

	def showStory(self, story):
		self._setStory(story)
		self._updateText()
		if story.fullText is None:
			self._articleTimer = wx.CallLater(ARTICLE_DELAY_MS, self._fetchArticle, story)

	def _updateText(self):
		story = self._story
		lines = [story.title]
		date = story.formatDate()
		lines.append("%s, %s" % (story.source, date) if date else story.source)
		lines.append("")
		if story.fullText:
			lines.append(story.fullText)
		else:
			if story.summary:
				lines.append(story.summary)
				lines.append("")
			if story.fullText is None:
				# Translators: Shown below the summary of a story while its full text is being downloaded.
				lines.append(_("Loading the full article..."))
			else:
				# Translators: Shown below the summary of a story when its full text could not be downloaded.
				lines.append(_("The full article is not available, only the summary is shown."))
		if story.link:
			lines.append("")
			lines.append(story.link)
		self.text.SetValue("\n".join(lines))
		self.text.SetInsertionPoint(0)

	def _fetchArticle(self, story):
		self._articleTimer = None

		def run():
			text = feeds.fetchArticle(story)
			wx.CallAfter(self._onArticle, story, text)

		threading.Thread(target=run, name="newsFeeds.article", daemon=True).start()

	def _onArticle(self, story, text):
		story.fullText = text
		# The window may have been closed, or another story selected, in the meantime.
		if not self or self._story is not story:
			return
		self._updateText()
		if text and self.text.HasFocus():
			# Translators: Announced when the full text of a story replaces its summary.
			ui.message(_("Full article loaded"))

	def onClear(self, evt):
		self._setStory(None)
		self._building = True
		try:
			self.tree.UnselectAll()
		finally:
			self._building = False
		self.text.Clear()

	# Search and refresh

	def onSearch(self, evt):
		self._filterWords = self.searchEdit.GetValue().casefold().split()
		self._setStory(None)
		self.text.Clear()
		self.buildTree()
		if not self._filterWords:
			# Translators: Announced when the search field is emptied and all stories are shown again.
			ui.message(_("Showing all stories"))
			return
		found = set()
		for result in type(self)._results or []:
			found.update(id(story) for story in result.stories if story.matches(self._filterWords))
		# Translators: Announced after a search, with the number of stories that match.
		ui.message(_("Stories found: {count}").format(count=len(found)))

	def refresh(self):
		if self._refreshing:
			return
		self._refreshing = True
		# Translators: Announced when the feeds start downloading.
		ui.message(_("Refreshing feeds..."))
		activeSources = sources.getActiveSources()
		itemsPerFeed = sources.getSetting("itemsPerFeed")

		def run():
			try:
				results = feeds.fetchAll(activeSources, itemsPerFeed)
			except Exception:
				results = []
			wx.CallAfter(self._onRefreshed, results)

		threading.Thread(target=run, name="newsFeeds.refresh", daemon=True).start()

	def _onRefreshed(self, results):
		type(self)._results = results
		if not self:
			return
		self._refreshing = False
		self._setStory(None)
		self.text.Clear()
		self.buildTree()
		loaded = [result for result in results if result.stories]
		count = sum(len(result.stories) for result in loaded)
		# Translators: Announced when the feeds have been downloaded.
		message = _("{count} stories loaded from {loaded} of {total} sources").format(
			count=count, loaded=len(loaded), total=len(results),
		)
		ui.message(message)
