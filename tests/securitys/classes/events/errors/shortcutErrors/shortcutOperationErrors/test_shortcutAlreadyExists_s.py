"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutAlreadyExists
    target = ShortcutTarget()
