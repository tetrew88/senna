"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusAccessEvent
    target = BusTarget()
