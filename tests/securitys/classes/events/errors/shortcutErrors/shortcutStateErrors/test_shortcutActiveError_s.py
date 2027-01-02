"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutActiveError
    target = ShortcutTarget()
