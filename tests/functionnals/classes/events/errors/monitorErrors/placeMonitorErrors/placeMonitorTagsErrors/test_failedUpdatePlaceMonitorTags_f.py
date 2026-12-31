"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedUpdatePlaceMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceMonitorTags
    target = PlaceMonitorTarget()