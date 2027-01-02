"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedUnregisterShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterShortcut
    target = ShortcutTarget()
