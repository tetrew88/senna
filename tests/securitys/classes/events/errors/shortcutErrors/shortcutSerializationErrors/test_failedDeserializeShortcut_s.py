"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedDeserializeShortcut import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeShortcut_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeShortcut

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeShortcut
    target = ShortcutTarget()
