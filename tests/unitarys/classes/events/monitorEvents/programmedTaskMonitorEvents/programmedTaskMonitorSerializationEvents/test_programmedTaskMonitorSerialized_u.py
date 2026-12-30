"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorSerialized
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorSerialized, ProgrammedTaskMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationEvent",
        "event": "programmed task monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor serialized event"
    }
