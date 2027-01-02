"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedRegisterShortcut import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterShortcut_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterShortcut

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterShortcut
    target = ShortcutTarget()
    mothers = (ShortcutStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "shortcutStorageError",
        "event": "failed register shortcut",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register shortcut error",
        "classDescription": "class contained all basic information/functinality of a failed register shortcut error"
    }
