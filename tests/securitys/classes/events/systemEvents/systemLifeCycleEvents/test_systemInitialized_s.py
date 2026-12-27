"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemInitialized
    target = SystemTarget()
