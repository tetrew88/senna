"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorMetadataEvent
    target = MeasureMonitorTarget()