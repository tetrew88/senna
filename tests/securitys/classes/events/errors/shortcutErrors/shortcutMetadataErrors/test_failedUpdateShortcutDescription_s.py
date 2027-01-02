"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutDescription
    target = ShortcutTarget()
