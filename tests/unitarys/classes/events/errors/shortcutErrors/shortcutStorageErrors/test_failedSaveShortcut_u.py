"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedSaveShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "shortcutStorageError",
        "event": "failed save shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed save shortcut error"
    }
