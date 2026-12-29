"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorSerialized
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorSerialized, ApplicationMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationEvent",
        "event": "application monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor serialized event",
        "classDescription": "class contained all basic information/functinality of an application monitor serialized event"
    }
