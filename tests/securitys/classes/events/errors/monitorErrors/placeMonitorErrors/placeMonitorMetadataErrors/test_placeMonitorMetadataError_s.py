"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.placeMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorMetadataError
    target = PlaceMonitorTarget()