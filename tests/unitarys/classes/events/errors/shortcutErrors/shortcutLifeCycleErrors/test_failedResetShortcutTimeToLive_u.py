"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedResetShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetShortcutTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetShortcutTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetShortcutTimeToLive
    target = ShortcutTarget()
    mothers = (ShortcutLifeCycleError,)
    defaultValues = {
        "eventType": "shortcutLifeCycleError",
        "event": "failed reset shortcut time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset shortcut time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset shortcut time to live error"
    }
