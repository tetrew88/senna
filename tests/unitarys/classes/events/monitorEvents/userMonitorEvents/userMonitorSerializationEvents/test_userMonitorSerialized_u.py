"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorSerializationEvents.userMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorSerialized
    target = UserMonitorTarget()
    mothers = (MonitorSerialized, UserMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationEvent",
        "event": "user monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a user monitor serialized event"
    }
