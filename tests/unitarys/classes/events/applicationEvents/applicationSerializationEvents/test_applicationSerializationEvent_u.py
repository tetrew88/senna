"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationSerializationEvent
    target = ApplicationTarget()
    mothers = (ClassSerializationEvent, ApplicationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationEvent",
        "event": "application serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application serialization event",
        "classDescription": "class contained all basic information/functinality of an application serialization event"
    }
