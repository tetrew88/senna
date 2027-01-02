"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedUpdateShortcutTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutTags
    target = ShortcutTarget()
