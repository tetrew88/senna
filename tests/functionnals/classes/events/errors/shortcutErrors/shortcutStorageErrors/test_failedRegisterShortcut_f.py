"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedRegisterShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterShortcut
    target = ShortcutTarget()
