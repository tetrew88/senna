"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorUnlocked
    target = MeasureMonitorTarget()