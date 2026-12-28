"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModInitialized
    target = ModTarget()
