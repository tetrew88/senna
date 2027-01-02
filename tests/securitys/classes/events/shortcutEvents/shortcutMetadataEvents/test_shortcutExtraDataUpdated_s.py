"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutExtraDataUpdated
    target = ShortcutTarget()
