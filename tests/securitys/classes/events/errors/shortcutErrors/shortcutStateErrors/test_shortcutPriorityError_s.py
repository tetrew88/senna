"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutPriorityError
    target = ShortcutTarget()
