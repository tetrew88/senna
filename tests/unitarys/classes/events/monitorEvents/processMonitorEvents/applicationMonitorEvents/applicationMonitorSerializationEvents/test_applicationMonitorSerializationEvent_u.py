"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorSerializationEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorSerializationEvent, ApplicationMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationEvent",
        "event": "application monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor serialization event",
        "classDescription": "class contained all basic information/functinality of an application monitor serialization event"
    }
