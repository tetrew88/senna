"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_modCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModCloned
    target = ModTarget()
