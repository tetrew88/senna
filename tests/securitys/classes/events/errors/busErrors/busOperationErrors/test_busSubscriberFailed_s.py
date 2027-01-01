"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busSubscriberFailed import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSubscriberFailed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSubscriberFailed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSubscriberFailed
    target = BusTarget()
