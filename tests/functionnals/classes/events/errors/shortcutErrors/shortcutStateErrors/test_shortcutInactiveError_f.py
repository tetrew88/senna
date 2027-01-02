"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutInactiveError
    target = ShortcutTarget()
