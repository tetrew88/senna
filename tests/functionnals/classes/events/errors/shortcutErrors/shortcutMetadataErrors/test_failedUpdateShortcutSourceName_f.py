"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcutSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcutSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcutSourceName
    target = ShortcutTarget()
