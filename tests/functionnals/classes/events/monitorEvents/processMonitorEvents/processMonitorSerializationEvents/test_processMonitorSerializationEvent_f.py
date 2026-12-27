"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorSerializationEvent
    target = ProcessMonitorTarget()
