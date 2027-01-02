"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeShortcutState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeShortcutState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeShortcutState
    target = ShortcutTarget()
