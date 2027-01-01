"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusSourceName
    target = BusTarget()
