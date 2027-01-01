"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedDeserializeBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeBus
    target = BusTarget()
