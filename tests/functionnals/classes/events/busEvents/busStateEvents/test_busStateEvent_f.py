"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStateEvent
    target = BusTarget()
