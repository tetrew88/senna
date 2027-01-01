"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTagsUpdated
    target = MeasureMonitorTarget()