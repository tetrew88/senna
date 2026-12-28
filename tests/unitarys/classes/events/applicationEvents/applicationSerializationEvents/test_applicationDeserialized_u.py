"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationDeserialized
    target = ApplicationTarget()
    mothers = (ApplicationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationEvent",
        "event": "application deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application deserialized event",
        "classDescription": "class contained all basic information/functinality of an application deserialized event"
    }
