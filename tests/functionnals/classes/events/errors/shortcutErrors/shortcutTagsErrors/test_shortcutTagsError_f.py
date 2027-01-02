"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.shortcutTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutTagsError
    target = ShortcutTarget()
