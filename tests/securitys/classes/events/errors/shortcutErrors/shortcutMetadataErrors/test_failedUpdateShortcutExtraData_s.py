"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutExtraData
    target = ShortcutTarget()
