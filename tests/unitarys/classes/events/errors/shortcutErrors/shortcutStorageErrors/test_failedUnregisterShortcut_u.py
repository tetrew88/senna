"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedUnregisterShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "shortcutStorageError",
        "event": "failed unregister shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed unregister shortcut error"
    }
