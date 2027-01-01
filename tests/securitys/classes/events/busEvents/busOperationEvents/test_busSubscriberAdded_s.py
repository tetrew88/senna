"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSubscriberAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSubscriberAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSubscriberAdded
    target = BusTarget()
