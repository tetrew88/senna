"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedSaveShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveShortcut
    target = ShortcutTarget()
