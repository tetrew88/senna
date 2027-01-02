"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedUpdateShortcutTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcutTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcutTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcutTags
    target = ShortcutTarget()
