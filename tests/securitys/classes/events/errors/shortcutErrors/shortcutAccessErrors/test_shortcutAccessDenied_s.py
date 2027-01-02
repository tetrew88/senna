"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutAccessDenied
    target = ShortcutTarget()
