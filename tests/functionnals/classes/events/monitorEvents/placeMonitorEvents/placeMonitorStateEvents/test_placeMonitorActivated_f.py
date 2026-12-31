"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorActivated
    target = PlaceMonitorTarget()