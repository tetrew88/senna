"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusOperationEvent
    target = BusTarget()
