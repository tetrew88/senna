"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTagRemoved
    target = MeasureMonitorTarget()