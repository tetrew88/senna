"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitorSourceName
    target = PlaceMonitorTarget()