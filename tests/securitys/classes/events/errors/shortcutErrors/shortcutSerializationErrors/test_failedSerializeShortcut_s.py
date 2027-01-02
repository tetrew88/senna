"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedSerializeShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeShortcut
    target = ShortcutTarget()
