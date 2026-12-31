"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorModificationDenied
    target = PlaceMonitorTarget()