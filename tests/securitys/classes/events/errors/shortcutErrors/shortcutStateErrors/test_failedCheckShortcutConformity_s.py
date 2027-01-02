"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedCheckShortcutConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckShortcutConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckShortcutConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckShortcutConformity
    target = ShortcutTarget()
