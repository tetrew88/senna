"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutTagsEvents.shortcutTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTagsUpdated
    target = ShortcutTarget()
