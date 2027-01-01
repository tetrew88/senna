"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_busInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusInitialized
    target = BusTarget()
