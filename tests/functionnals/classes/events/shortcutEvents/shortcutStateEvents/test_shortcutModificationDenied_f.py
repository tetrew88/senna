"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutStateEvents.shortcutModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutModificationDenied
    target = ShortcutTarget()
