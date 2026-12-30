"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorDeserialized
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorDeserialized, ProgrammedTaskMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationEvent",
        "event": "programmed task monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor deserialized event"
    }
