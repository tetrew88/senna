"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedUpdateShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcut
    target = ShortcutTarget()
