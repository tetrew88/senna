"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTagsEvent
    target = ShortcutTarget()
