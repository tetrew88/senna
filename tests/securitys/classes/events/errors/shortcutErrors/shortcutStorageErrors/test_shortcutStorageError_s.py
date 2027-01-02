"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.shortcutStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutStorageError
    target = ShortcutTarget()
