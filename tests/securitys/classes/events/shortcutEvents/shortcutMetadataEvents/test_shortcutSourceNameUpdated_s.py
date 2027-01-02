"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutSourceNameUpdated
    target = ShortcutTarget()
