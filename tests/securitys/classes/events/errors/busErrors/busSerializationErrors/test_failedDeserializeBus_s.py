"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedDeserializeBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeBus
    target = BusTarget()
