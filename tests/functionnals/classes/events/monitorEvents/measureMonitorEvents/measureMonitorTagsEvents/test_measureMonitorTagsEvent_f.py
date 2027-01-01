"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTagsEvent
    target = MeasureMonitorTarget()