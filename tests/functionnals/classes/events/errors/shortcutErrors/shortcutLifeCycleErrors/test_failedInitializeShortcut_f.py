"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.failedInitializeShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeShortcut
    target = ShortcutTarget()
