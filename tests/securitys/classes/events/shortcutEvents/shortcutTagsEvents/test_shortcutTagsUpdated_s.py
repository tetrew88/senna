"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTagsUpdated
    target = ShortcutTarget()
