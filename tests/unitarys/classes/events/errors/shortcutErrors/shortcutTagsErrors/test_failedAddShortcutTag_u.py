"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedAddShortcutTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddShortcutTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddShortcutTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddShortcutTag
    target = ShortcutTarget()
    mothers = (ShortcutTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "shortcutTagsError",
        "event": "failed add shortcut tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add shortcut tag error",
        "classDescription": "class contained all basic information/functinality of a failed add shortcut tag error"
    }
