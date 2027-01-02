"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.failedAddShortcutTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddShortcutTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddShortcutTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddShortcutTag
    target = ShortcutTarget()
