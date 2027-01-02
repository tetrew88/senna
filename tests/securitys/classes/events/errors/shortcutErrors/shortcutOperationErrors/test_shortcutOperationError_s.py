"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutOperationError
    target = ShortcutTarget()
