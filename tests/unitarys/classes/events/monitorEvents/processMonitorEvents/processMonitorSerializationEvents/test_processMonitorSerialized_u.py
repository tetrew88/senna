"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorSerialized
    target = ProcessMonitorTarget()
    mothers = (MonitorSerialized, ProcessMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationEvent",
        "event": "process monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a process monitor serialized event"
    }
