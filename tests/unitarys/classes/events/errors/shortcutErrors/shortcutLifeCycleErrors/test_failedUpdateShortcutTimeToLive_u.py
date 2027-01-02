"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateShortcutTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateShortcutTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateShortcutTimeToLive
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed update shortcut time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update shortcut time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update shortcut time to live error"
    }
