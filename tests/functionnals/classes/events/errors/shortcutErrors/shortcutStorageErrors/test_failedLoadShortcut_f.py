"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStorageErrors.failedLoadShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadShortcut
    target = ShortcutTarget()
