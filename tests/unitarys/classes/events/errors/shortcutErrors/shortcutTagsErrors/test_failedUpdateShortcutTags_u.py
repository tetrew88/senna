"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedUpdateShortcutTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutTags
    target = ShortcutTarget()
    mothers = (ShortcutTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "shortcutTagsError",
        "event": "failed update shortcut tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut tags error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut tags error"
    }
