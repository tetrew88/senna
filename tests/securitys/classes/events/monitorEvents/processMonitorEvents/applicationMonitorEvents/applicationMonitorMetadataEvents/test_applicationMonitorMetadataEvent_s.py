"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorMetadataEvent
    target = ApplicationMonitorTarget()
