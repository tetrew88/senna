"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcutTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcutTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcutTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcutTimeToLive
    target = ShortcutTarget()
