"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorSerializationEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorSerializationEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationEvent",
        "event": "programmed task monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor serialization event"
    }
