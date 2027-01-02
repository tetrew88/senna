"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutAccessError
    target = ShortcutTarget()
