"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTagAdded
    target = ShortcutTarget()
