"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorAccessDenied
    target = PlaceMonitorTarget()