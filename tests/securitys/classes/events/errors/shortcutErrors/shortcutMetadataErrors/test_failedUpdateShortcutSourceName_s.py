"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutSourceName
    target = ShortcutTarget()
