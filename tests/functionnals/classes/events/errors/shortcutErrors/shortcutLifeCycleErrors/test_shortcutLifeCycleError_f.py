"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutLifeCycleError
    target = ShortcutTarget()
