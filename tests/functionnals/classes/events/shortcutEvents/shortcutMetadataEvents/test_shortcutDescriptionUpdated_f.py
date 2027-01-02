"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutDescriptionUpdated
    target = ShortcutTarget()
