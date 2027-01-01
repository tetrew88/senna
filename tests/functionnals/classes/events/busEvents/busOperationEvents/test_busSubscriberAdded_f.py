"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSubscriberAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSubscriberAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSubscriberAdded
    target = BusTarget()
