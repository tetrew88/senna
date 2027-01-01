"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorSaved
    target = MeasureMonitorTarget()