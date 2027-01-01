"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusEvent
    target = BusTarget()
