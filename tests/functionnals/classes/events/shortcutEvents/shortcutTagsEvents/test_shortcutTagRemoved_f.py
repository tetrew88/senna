"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTagRemoved
    target = ShortcutTarget()
