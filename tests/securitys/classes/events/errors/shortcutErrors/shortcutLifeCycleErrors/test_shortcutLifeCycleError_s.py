"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutLifeCycleError
    target = ShortcutTarget()
