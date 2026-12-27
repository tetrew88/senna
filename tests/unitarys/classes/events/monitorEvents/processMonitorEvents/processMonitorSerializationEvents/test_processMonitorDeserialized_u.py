"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorSerializationEvents.processMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorDeserialized
    target = ProcessMonitorTarget()
    mothers = (MonitorDeserialized, ProcessMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationEvent",
        "event": "process monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a process monitor deserialized event"
    }
