"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusExtraData
    target = BusTarget()
