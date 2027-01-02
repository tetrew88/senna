"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutExpiredError
    target = ShortcutTarget()
