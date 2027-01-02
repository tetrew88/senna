"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutAccessError
    target = ShortcutTarget()
