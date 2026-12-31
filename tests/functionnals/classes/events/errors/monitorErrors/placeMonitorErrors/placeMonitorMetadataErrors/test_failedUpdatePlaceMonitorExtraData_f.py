"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitorExtraData
    target = PlaceMonitorTarget()