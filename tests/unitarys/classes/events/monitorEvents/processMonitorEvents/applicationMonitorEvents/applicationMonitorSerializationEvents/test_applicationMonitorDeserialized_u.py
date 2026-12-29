"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorDeserialized
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorDeserialized, ApplicationMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationEvent",
        "event": "application monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of an application monitor deserialized event"
    }
