"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutNotFound
    target = ShortcutTarget()
