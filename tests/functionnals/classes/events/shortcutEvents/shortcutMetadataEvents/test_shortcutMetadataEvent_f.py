"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutMetadataEvent
    target = ShortcutTarget()
