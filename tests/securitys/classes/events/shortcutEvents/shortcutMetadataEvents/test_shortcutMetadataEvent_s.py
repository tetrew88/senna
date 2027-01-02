"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutMetadataEvent
    target = ShortcutTarget()
