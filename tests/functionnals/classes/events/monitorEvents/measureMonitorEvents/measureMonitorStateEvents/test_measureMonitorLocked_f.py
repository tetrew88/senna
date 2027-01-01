"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorLocked
    target = MeasureMonitorTarget()