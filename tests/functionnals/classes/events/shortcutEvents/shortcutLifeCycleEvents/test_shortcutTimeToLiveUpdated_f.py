"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTimeToLiveUpdated
    target = ShortcutTarget()
