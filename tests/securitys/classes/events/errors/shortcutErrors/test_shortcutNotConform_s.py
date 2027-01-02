"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutNotConform
    target = ShortcutTarget()
