"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusDescription
    target = BusTarget()
