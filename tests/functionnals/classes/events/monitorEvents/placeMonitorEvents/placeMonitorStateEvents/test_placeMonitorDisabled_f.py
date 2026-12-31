"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorDisabled
    target = PlaceMonitorTarget()