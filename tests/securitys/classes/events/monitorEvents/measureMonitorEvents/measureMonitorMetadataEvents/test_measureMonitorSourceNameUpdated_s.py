"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorSourceNameUpdated
    target = MeasureMonitorTarget()