"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeShortcutPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeShortcutPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeShortcutPriority
    target = ShortcutTarget()
