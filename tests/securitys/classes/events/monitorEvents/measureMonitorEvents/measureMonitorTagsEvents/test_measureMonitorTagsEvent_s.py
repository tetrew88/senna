"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTagsEvent
    target = MeasureMonitorTarget()