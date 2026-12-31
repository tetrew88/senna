"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitorDescription
    target = PlaceMonitorTarget()