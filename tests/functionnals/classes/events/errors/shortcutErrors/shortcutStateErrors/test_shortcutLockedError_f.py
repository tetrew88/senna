"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutLockedError
    target = ShortcutTarget()
