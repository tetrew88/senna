"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStarted
    target = MeasureMonitorTarget()