"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTagAdded
    target = ShortcutTarget()
