"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorActivated
    target = MeasureMonitorTarget()