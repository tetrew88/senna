"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutChecksumVerified
    target = ShortcutTarget()
