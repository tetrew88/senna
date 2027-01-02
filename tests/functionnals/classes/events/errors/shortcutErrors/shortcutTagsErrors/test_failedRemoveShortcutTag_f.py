"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedRemoveShortcutTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveShortcutTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveShortcutTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveShortcutTag
    target = ShortcutTarget()
