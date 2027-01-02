"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutError
    target = ShortcutTarget()
