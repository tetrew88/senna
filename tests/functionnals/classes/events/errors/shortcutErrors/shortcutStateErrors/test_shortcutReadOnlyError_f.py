"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.shortcutReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutReadOnlyError
    target = ShortcutTarget()
