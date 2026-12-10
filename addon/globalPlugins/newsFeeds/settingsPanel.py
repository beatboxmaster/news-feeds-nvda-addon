# News Feeds add-on for NVDA
# The add-on's category in the NVDA settings dialog.

import wx

import addonHandler
import gui
from gui import guiHelper, nvdaControls
from gui.settingsDialogs import SettingsPanel

from . import countries
from . import sources

addonHandler.initTranslation()


class SourceDialog(wx.Dialog):
	"""Asks for the name and address of a custom source."""

	def __init__(self, parent, title, name="", url=""):
		super().__init__(parent, title=title)
		mainSizer = wx.BoxSizer(wx.VERTICAL)
		sHelper = guiHelper.BoxSizerHelper(self, orientation=wx.VERTICAL)
		# Translators: The label of the field for the name of a custom source.
		self.nameEdit = sHelper.addLabeledControl(_("&Name:"), wx.TextCtrl, value=name, size=self.FromDIP(wx.Size(350, -1)))
		# Translators: The label of the field for the address of a custom source.
		self.urlEdit = sHelper.addLabeledControl(_("&Feed address (RSS or Atom):"), wx.TextCtrl, value=url, size=self.FromDIP(wx.Size(350, -1)))
		sHelper.addDialogDismissButtons(self.CreateButtonSizer(wx.OK | wx.CANCEL))
		mainSizer.Add(sHelper.sizer, border=guiHelper.BORDER_FOR_DIALOGS, flag=wx.ALL)
		self.SetSizer(mainSizer)
		mainSizer.Fit(self)
		self.Bind(wx.EVT_BUTTON, self.onOk, id=wx.ID_OK)
		self.nameEdit.SetFocus()
		self.CentreOnScreen()

	def getSource(self):
		url = self.urlEdit.GetValue().strip()
		if url and "://" not in url:
			url = "https://" + url
		return self.nameEdit.GetValue().strip(), url

	def onOk(self, evt):
		name, url = self.getSource()
		if not name:
			# Translators: An error shown when a custom source has no name.
			self._error(_("Please enter a name for this source."), self.nameEdit)
		elif not url.lower().startswith(("http://", "https://")) or len(url.split("://", 1)[1]) < 3:
			# Translators: An error shown when the address of a custom source is not a web address.
			self._error(_("Please enter the web address of an RSS or Atom feed."), self.urlEdit)
		else:
			evt.Skip()

	def _error(self, message, control):
		# Translators: The title of an error message.
		gui.messageBox(message, _("Error"), wx.OK | wx.ICON_ERROR, self)
		control.SetFocus()


class NewsSettingsPanel(SettingsPanel):
	# Translators: The name of the add-on's category in the NVDA settings dialog.
	title = _("News Feeds")

	def makeSettings(self, settingsSizer):
		sHelper = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
		self._sources = sources.loadCustomSources()

		# The values of the country choices, in the order they are listed.
		self._countryCodes = [sources.AUTOMATIC, countries.INTERNATIONAL]
		detected = countries.getCountry(countries.detectCountry())
		choices = [
			# Translators: The first choice of the country setting, with the country of the Windows region settings.
			_("Automatic, from the Windows region ({country})").format(country=detected.displayName),
			# Translators: The choice of the country setting that shows international news services.
			_("International"),
		]
		for country in countries.sortedCountries():
			self._countryCodes.append(country.code)
			choices.append(country.displayName)
		self.countryChoice = sHelper.addLabeledControl(
			# Translators: The label of the setting that chooses whose news sources are shown.
			_("&Country:"),
			wx.Choice,
			choices=choices,
		)
		current = sources.getSetting("country")
		self.countryChoice.SetSelection(self._countryCodes.index(current) if current in self._countryCodes else 0)

		# Translators: The label of a checkbox in the add-on's settings.
		self.internationalCheckBox = sHelper.addItem(wx.CheckBox(self, label=_("Also show &international news services")))
		self.internationalCheckBox.SetValue(sources.getSetting("includeInternational"))
		self.countryChoice.Bind(wx.EVT_CHOICE, lambda evt: self._updateInternational())
		self._updateInternational()

		# Translators: The label of a checkbox in the add-on's settings.
		self.refreshCheckBox = sHelper.addItem(wx.CheckBox(self, label=_("&Refresh the feeds when the window is opened")))
		self.refreshCheckBox.SetValue(sources.getSetting("refreshOnOpen"))

		self.itemsSpin = sHelper.addLabeledControl(
			# Translators: The label of a setting in the add-on's settings.
			_("&Items per feed:"),
			nvdaControls.SelectOnFocusSpinCtrl,
			min=sources.MIN_ITEMS,
			max=sources.MAX_ITEMS,
			initial=sources.getSetting("itemsPerFeed"),
		)
		self.topStoriesSpin = sHelper.addLabeledControl(
			# Translators: The label of a setting in the add-on's settings.
			_("Number of &top stories:"),
			nvdaControls.SelectOnFocusSpinCtrl,
			min=sources.MIN_ITEMS,
			max=sources.MAX_ITEMS,
			initial=sources.getSetting("topStories"),
		)

		# Translators: The label of a checkbox in the add-on's settings.
		self.builtInCheckBox = sHelper.addItem(wx.CheckBox(self, label=_("Use the &built-in sources")))
		self.builtInCheckBox.SetValue(sources.getSetting("useBuiltInSources"))

		self.sourcesList = sHelper.addLabeledControl(
			# Translators: The label of the list of custom sources in the add-on's settings.
			_("&Custom sources:"),
			wx.ListBox,
			choices=[self._label(source) for source in self._sources],
			size=self.FromDIP(wx.Size(400, 150)),
		)
		self.sourcesList.Bind(wx.EVT_LISTBOX, lambda evt: self._updateControls())
		if self._sources:
			self.sourcesList.SetSelection(0)

		bHelper = guiHelper.ButtonHelper(wx.HORIZONTAL)
		# Translators: The label of a button in the add-on's settings.
		self.addButton = bHelper.addButton(self, label=_("&Add..."))
		self.addButton.Bind(wx.EVT_BUTTON, self.onAdd)
		# Translators: The label of a button in the add-on's settings.
		self.removeButton = bHelper.addButton(self, label=_("Re&move"))
		self.removeButton.Bind(wx.EVT_BUTTON, self.onRemove)
		# Translators: The label of a button in the add-on's settings.
		self.editButton = bHelper.addButton(self, label=_("&Edit..."))
		self.editButton.Bind(wx.EVT_BUTTON, self.onEdit)
		# Translators: The label of a button in the add-on's settings.
		self.moveUpButton = bHelper.addButton(self, label=_("Move &up"))
		self.moveUpButton.Bind(wx.EVT_BUTTON, lambda evt: self._move(-1))
		# Translators: The label of a button in the add-on's settings.
		self.moveDownButton = bHelper.addButton(self, label=_("Move &down"))
		self.moveDownButton.Bind(wx.EVT_BUTTON, lambda evt: self._move(1))
		sHelper.addItem(bHelper)
		self._updateControls()

	def _updateInternational(self):
		# The international sources are already shown when International is the chosen country.
		chosen = self._countryCodes[self.countryChoice.GetSelection()]
		self.internationalCheckBox.Enable(chosen != countries.INTERNATIONAL)

	@staticmethod
	def _label(source):
		return "%s: %s" % source

	def _updateControls(self):
		"""Enables only the controls that can do something with the current list and selection."""
		index = self.sourcesList.GetSelection()
		count = len(self._sources)
		states = (
			(self.removeButton, index != wx.NOT_FOUND),
			(self.editButton, index != wx.NOT_FOUND),
			(self.moveUpButton, index != wx.NOT_FOUND and index > 0),
			(self.moveDownButton, index != wx.NOT_FOUND and index < count - 1),
		)
		for button, enabled in states:
			if not enabled and button.HasFocus():
				# A disabled control cannot keep the focus.
				self.sourcesList.SetFocus()
			button.Enable(enabled)
		# The built-in sources can only be turned off when there are custom sources to use instead.
		if not count:
			self.builtInCheckBox.SetValue(True)
		self.builtInCheckBox.Enable(bool(count))

	def _refreshList(self, selection):
		self.sourcesList.Set([self._label(source) for source in self._sources])
		if self._sources:
			self.sourcesList.SetSelection(max(0, min(selection, len(self._sources) - 1)))
		self._updateControls()

	def _askSource(self, title, name="", url=""):
		with SourceDialog(self, title, name, url) as dialog:
			if dialog.ShowModal() != wx.ID_OK:
				return None
			return dialog.getSource()

	def onAdd(self, evt):
		# Translators: The title of the dialog for adding a custom source.
		source = self._askSource(_("Add source"))
		if source:
			self._sources.append(source)
			self._refreshList(len(self._sources) - 1)
			self.sourcesList.SetFocus()

	def onEdit(self, evt):
		index = self.sourcesList.GetSelection()
		if index == wx.NOT_FOUND:
			return
		# Translators: The title of the dialog for editing a custom source.
		source = self._askSource(_("Edit source"), *self._sources[index])
		if source:
			self._sources[index] = source
			self._refreshList(index)
			self.sourcesList.SetFocus()

	def onRemove(self, evt):
		index = self.sourcesList.GetSelection()
		if index == wx.NOT_FOUND:
			return
		del self._sources[index]
		self._refreshList(index)

	def _move(self, offset):
		index = self.sourcesList.GetSelection()
		target = index + offset
		if index == wx.NOT_FOUND or not 0 <= target < len(self._sources):
			return
		self._sources[index], self._sources[target] = self._sources[target], self._sources[index]
		self._refreshList(target)

	def onSave(self):
		country = self._countryCodes[self.countryChoice.GetSelection()]
		builtInChanged = (
			country != sources.getSetting("country")
			or self.internationalCheckBox.GetValue() != sources.getSetting("includeInternational")
		)
		sources.setSetting("country", country)
		sources.setSetting("includeInternational", self.internationalCheckBox.GetValue())
		if builtInChanged:
			# The stories kept from last time belong to the previous choice of sources.
			from .newsDialog import NewsDialog
			NewsDialog.clearResults()
		sources.setSetting("refreshOnOpen", self.refreshCheckBox.GetValue())
		sources.setSetting("itemsPerFeed", self.itemsSpin.GetValue())
		sources.setSetting("topStories", self.topStoriesSpin.GetValue())
		sources.setSetting("useBuiltInSources", self.builtInCheckBox.GetValue() or not self._sources)
		sources.saveCustomSources(self._sources)
