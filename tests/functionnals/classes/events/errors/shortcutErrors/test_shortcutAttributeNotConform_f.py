"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutAttributeNotConform
    target = ShortcutTarget()
