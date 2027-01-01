"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorDescriptionUpdated
    target = MeasureMonitorTarget()