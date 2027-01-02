"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedCloneShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneShortcut
    target = ShortcutTarget()
