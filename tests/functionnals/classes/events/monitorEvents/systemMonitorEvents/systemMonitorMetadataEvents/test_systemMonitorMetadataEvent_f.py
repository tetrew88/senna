"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorMetadataEvent
    target = SystemMonitorTarget()
