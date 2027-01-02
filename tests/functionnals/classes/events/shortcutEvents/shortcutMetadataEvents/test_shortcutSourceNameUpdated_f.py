"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutSourceNameUpdated
    target = ShortcutTarget()
