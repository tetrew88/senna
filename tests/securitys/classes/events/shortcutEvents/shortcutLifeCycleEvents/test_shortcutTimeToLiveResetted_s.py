"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTimeToLiveResetted
    target = ShortcutTarget()
