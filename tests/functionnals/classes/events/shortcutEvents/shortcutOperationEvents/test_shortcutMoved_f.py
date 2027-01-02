"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutOperationEvents.shortcutMoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutMoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutMoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutMoved
    target = ShortcutTarget()
