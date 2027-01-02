"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedUnregisterShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterShortcut
    target = ShortcutTarget()
