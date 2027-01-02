"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutDescriptionUpdated
    target = ShortcutTarget()
