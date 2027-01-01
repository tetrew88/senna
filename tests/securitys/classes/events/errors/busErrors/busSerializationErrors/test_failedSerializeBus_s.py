"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedSerializeBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeBus
    target = BusTarget()
