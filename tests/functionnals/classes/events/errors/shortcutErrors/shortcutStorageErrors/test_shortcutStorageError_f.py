"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.shortcutStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutStorageError
    target = ShortcutTarget()
