"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.shortcutSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutSerializationError
    target = ShortcutTarget()
