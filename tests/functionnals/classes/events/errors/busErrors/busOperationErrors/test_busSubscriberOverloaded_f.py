"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberOverloaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSubscriberOverloaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSubscriberOverloaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSubscriberOverloaded
    target = BusTarget()
