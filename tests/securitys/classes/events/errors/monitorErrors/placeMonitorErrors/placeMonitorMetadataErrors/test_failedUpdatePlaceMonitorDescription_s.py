"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitorDescription
    target = PlaceMonitorTarget()