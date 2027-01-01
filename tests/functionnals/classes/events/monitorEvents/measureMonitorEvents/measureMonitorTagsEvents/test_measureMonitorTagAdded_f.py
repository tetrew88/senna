"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTagAdded
    target = MeasureMonitorTarget()