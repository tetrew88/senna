"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberFailed import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSubscriberFailed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSubscriberFailed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSubscriberFailed
    target = BusTarget()
