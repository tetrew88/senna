"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedChangeShortcutPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeShortcutPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeShortcutPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeShortcutPriority
    target = ShortcutTarget()
