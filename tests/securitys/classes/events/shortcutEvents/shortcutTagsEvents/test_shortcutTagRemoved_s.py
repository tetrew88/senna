"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTagRemoved
    target = ShortcutTarget()
