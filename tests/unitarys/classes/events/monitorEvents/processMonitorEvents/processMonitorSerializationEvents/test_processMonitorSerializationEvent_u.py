"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorSerializationEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorSerializationEvent, ProcessMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationEvent",
        "event": "process monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a process monitor serialization event"
    }
