"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutUnlockedError
    target = ShortcutTarget()
