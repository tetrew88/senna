"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.shortcutTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_shortcutTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ShortcutTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ShortcutTagsError
    target = ShortcutTarget()
    mothers = (ClassTagsError, ShortcutError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "shortcutTagsError",
        "event": "shortcut tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut tags error",
        "classDescription": "class contained all basic information/functinality of all shortcut tags error of the core"
    }
