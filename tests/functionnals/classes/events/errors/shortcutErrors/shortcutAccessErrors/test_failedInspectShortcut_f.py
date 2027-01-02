"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedInspectShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectShortcut
    target = ShortcutTarget()
