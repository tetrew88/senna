"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitorExtraData
    target = PlaceMonitorTarget()