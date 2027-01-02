"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedResetShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetShortcutTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetShortcutTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetShortcutTimeToLive
    target = ShortcutTarget()
