"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.shortcutSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutSerializationError
    target = ShortcutTarget()
