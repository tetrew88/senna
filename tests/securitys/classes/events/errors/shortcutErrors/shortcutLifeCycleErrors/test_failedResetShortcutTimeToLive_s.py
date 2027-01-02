"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedResetShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetShortcutTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetShortcutTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetShortcutTimeToLive
    target = ShortcutTarget()
