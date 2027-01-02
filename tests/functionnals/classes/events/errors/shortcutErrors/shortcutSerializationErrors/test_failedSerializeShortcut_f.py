"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutSerializationErrors.failedSerializeShortcut import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeShortcut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeShortcut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeShortcut
    target = ShortcutTarget()
