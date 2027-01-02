"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedRegisterShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterShortcut
    target = ShortcutTarget()
