"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutLifeCycleEvents.shortcutTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTimeToLiveResetted
    target = ShortcutTarget()
