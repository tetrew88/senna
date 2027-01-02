"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedDeserializeShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeShortcut
    target = ShortcutTarget()
