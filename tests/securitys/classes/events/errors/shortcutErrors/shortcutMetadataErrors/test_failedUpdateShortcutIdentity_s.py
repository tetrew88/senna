"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateShortcutIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateShortcutIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateShortcutIdentity
    target = ShortcutTarget()
