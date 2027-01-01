"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busSerializationErrors.failedSerializeBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeBus
    target = BusTarget()
