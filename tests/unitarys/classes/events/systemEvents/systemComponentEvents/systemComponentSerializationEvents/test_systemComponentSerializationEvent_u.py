"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentSerializationEvent
    target = SystemComponentTarget()
    mothers = (ClassSerializationEvent, SystemComponentEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationEvent",
        "event": "system component serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component serialization event",
        "classDescription": "class contained all basic information/functinality of a system component serialization event"
    }
