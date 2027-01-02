"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.failedMoveShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedMoveShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedMoveShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedMoveShortcut
    target = ShortcutTarget()
