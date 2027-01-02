"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutOperationError
    target = ShortcutTarget()
