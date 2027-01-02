"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutAccessEvents.shortcutChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutChecksumVerified
    target = ShortcutTarget()
