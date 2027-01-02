"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_shortcutIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ShortcutIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ShortcutIdentityUpdated
    target = ShortcutTarget()
