"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberOverloaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSubscriberOverloaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSubscriberOverloaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSubscriberOverloaded
    target = BusTarget()
