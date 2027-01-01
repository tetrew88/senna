"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSubscriberRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSubscriberRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSubscriberRemoved
    target = BusTarget()
