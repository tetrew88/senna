"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTagAdded
    target = MeasureMonitorTarget()