"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_busInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusInitialized
    target = BusTarget()
