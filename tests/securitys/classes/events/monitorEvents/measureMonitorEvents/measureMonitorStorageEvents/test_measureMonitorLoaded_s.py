"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorLoaded
    target = MeasureMonitorTarget()