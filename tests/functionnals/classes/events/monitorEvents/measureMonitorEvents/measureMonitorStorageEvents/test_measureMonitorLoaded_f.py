"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorLoaded
    target = MeasureMonitorTarget()