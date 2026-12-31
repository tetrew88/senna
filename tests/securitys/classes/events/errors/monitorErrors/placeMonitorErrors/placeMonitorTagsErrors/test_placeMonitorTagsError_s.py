"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.placeMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTagsError
    target = PlaceMonitorTarget()