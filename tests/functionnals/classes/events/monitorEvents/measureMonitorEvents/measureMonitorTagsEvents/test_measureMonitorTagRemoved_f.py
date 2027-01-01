"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTagRemoved
    target = MeasureMonitorTarget()