"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorDeserialized
    target = UserMonitorTarget()
    mothers = (MonitorDeserialized, UserMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationEvent",
        "event": "user monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a user monitor deserialized event"
    }
