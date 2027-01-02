"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.shortcutAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutAccessDenied
    target = ShortcutTarget()
