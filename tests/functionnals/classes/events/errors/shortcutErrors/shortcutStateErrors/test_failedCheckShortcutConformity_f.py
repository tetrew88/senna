"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedCheckShortcutConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckShortcutConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckShortcutConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckShortcutConformity
    target = ShortcutTarget()
