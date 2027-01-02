"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutMetadataErrors.shortcutMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutMetadataError
    target = ShortcutTarget()
