"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedLoadShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadShortcut
    target = ShortcutTarget()
