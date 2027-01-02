"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutActivated
    target = ShortcutTarget()
