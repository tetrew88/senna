"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutActiveError
    target = ShortcutTarget()
