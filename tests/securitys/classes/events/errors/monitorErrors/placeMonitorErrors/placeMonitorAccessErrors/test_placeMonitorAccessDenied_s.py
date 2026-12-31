"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorAccessDenied
    target = PlaceMonitorTarget()