"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutOperationErrors.shortcutAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutAlreadyExists
    target = ShortcutTarget()
