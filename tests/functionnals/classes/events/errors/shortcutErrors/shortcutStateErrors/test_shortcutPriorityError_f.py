"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutPriorityError
    target = ShortcutTarget()
