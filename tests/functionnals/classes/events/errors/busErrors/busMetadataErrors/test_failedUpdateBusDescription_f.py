"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusDescription
    target = BusTarget()
