# News Feeds add-on for NVDA
# Read the news of your country from one window.

import wx

import addonHandler
import globalPluginHandler
import globalVars
import gui
import languageHandler
from gui.settingsDialogs import NVDASettingsDialog
from scriptHandler import script

addonHandler.initTranslation()

from . import countries  # noqa: E402

# The country names are marked in countries.py, which does not depend on NVDA, and translated and sorted
# in NVDA's language here.
countries.setTranslator(_, languageHandler.getLanguage())

# Translators: The name of the add-on, used for its menu item, window and input gestures category.
ADDON_SUMMARY = _("News Feeds")


class GlobalPlugin(globalPluginHandler.GlobalPlugin):

	scriptCategory = ADDON_SUMMARY

	def __init__(self):
		super().__init__()
		self._menuItem = None
		# The add-on reads the network and the configuration, so it stays off on secure screens.
		if globalVars.appArgs.secure:
			return
		from .settingsPanel import NewsSettingsPanel
		self._settingsPanel = NewsSettingsPanel
		NVDASettingsDialog.categoryClasses.append(NewsSettingsPanel)
		toolsMenu = gui.mainFrame.sysTrayIcon.toolsMenu
		# Translators: The label of the add-on's item in the NVDA Tools menu.
		self._menuItem = toolsMenu.Append(wx.ID_ANY, _("&News Feeds..."))
		gui.mainFrame.sysTrayIcon.Bind(wx.EVT_MENU, lambda evt: self._openDialog(), self._menuItem)

	def terminate(self):
		super().terminate()
		if self._menuItem is None:
			return
		try:
			NVDASettingsDialog.categoryClasses.remove(self._settingsPanel)
		except ValueError:
			pass
		try:
			gui.mainFrame.sysTrayIcon.toolsMenu.Remove(self._menuItem)
		except Exception:
			pass
		from .newsDialog import NewsDialog
		if NewsDialog._instance:
			NewsDialog._instance.Close()

	def _openDialog(self):
		from .newsDialog import NewsDialog
		NewsDialog.open()

	@script(
		# Translators: The description of the command that opens the add-on's window.
		description=_("Opens the News Feeds window"),
		gesture="kb:NVDA+alt+n",
	)
	def script_openNewsDialog(self, gesture):
		if globalVars.appArgs.secure:
			return
		wx.CallAfter(self._openDialog)
