"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutNotFound
    target = ShortcutTarget()
