"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorModificationDenied
    target = MeasureMonitorTarget()