"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedAddShortcutTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddShortcutTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddShortcutTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddShortcutTag
    target = ShortcutTarget()
