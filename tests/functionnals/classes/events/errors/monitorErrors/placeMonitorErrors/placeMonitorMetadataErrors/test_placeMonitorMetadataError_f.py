"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.placeMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorMetadataError
    target = PlaceMonitorTarget()