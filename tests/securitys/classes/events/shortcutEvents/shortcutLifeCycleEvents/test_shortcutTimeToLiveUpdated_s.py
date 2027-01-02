"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTimeToLiveUpdated
    target = ShortcutTarget()
