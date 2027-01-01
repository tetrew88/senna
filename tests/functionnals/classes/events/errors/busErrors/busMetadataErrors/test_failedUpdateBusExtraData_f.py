"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusExtraData
    target = BusTarget()
