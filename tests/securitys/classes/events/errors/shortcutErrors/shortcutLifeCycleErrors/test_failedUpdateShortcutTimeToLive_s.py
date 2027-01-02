"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutTimeToLive
    target = ShortcutTarget()
