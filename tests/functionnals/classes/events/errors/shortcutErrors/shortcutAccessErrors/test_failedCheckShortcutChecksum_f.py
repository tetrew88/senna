"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.failedCheckShortcutChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckShortcutChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckShortcutChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckShortcutChecksum
    target = ShortcutTarget()
