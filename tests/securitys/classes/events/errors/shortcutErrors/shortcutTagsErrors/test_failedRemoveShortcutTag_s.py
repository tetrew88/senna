"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedRemoveShortcutTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveShortcutTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveShortcutTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveShortcutTag
    target = ShortcutTarget()
