"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutExtraDataUpdated
    target = ShortcutTarget()
