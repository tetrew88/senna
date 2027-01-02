"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutTagsErrors.shortcutTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutTagsError
    target = ShortcutTarget()
