"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedUpdatePlaceMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitorTags
    target = PlaceMonitorTarget()