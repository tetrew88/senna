"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSubscriberRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSubscriberRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSubscriberRemoved
    target = BusTarget()
