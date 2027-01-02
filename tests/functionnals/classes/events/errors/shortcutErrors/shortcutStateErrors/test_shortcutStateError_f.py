"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutStateError
    target = ShortcutTarget()
