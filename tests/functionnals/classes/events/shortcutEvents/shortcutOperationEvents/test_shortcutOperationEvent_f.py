"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutOperationEvent
    target = ShortcutTarget()
