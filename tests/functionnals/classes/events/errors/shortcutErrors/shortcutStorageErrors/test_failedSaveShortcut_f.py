"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedSaveShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveShortcut
    target = ShortcutTarget()
