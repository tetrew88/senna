"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationSerialized
    target = ApplicationTarget()
    mothers = (ApplicationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationEvent",
        "event": "application serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application serialized event",
        "classDescription": "class contained all basic information/functinality of an application serialized event"
    }
