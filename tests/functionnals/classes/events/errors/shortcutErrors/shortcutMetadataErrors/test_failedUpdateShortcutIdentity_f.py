"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.failedUpdateShortcutIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateShortcutIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateShortcutIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateShortcutIdentity
    target = ShortcutTarget()
