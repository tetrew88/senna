"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutAttributeNotConform
    target = ShortcutTarget()
