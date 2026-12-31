"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.placeMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorAccessError
    target = PlaceMonitorTarget()