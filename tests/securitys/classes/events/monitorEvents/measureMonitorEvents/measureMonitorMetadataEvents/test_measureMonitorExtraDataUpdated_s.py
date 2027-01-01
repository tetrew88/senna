"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorExtraDataUpdated
    target = MeasureMonitorTarget()