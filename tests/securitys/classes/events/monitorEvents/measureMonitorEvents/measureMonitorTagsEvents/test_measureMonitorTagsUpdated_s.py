"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTagsUpdated
    target = MeasureMonitorTarget()