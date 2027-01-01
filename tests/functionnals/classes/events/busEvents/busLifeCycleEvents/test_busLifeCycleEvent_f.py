"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusLifeCycleEvent
    target = BusTarget()
