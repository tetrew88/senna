"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutMoved
    target = ShortcutTarget()
