"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorMetadataEvent
    target = ProcessMonitorTarget()
