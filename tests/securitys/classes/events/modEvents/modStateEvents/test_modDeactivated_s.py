"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modDeactivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDeactivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDeactivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDeactivated
    target = ModTarget()
