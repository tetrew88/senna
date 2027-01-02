"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedInspectShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectShortcut
    target = ShortcutTarget()
