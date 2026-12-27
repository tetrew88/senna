"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorSerializationEvent
    target = ProcessMonitorTarget()
