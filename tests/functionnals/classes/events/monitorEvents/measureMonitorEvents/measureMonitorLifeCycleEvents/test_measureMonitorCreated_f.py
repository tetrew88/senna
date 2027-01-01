"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorCreated
    target = MeasureMonitorTarget()