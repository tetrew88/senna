"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTagsEvent
    target = ShortcutTarget()
