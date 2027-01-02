"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedRemoveShortcutTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveShortcutTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveShortcutTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveShortcutTag
    target = ShortcutTarget()
    mothers = (ShortcutTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "shortcutTagsError",
        "event": "failed remove shortcut tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove shortcut tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove shortcut tag error"
    }
