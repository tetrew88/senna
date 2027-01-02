"""extra import"""
import unittest

"""core imports"""
from classes.events.shortcutEvents.shortcutMetadataEvents.shortcutIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_shortcutIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ShortcutIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ShortcutIdentityUpdated
    target = ShortcutTarget()
