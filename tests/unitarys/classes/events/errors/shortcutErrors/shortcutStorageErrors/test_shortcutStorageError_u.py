"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.shortcutStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutStorageError
    target = ShortcutTarget()
    mothers = (ClassStorageError, ShortcutError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "shortcutStorageError",
        "event": "shortcut storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut storage error",
        "classDescription": "class contained all basic information/functinality of all shortcut storage error of the core"
    }
