"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcutDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcutDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcutDescription
    target = ShortcutTarget()
