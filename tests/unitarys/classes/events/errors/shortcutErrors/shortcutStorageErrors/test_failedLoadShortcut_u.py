"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedLoadShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "shortcutStorageError",
        "event": "failed load shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed load shortcut error"
    }
