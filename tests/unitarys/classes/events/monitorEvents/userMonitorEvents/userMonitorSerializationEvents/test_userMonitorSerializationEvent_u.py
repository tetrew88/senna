"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorSerializationEvent
    target = UserMonitorTarget()
    mothers = (MonitorSerializationEvent, UserMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationEvent",
        "event": "user monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a user monitor serialization event"
    }
