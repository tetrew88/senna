"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutLifeCycleErrors.shortcutExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutExpiredError
    target = ShortcutTarget()
