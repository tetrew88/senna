"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModInitialized
    target = ModTarget()
