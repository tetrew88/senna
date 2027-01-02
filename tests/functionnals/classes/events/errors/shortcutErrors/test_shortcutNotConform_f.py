"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutNotConform
    target = ShortcutTarget()
