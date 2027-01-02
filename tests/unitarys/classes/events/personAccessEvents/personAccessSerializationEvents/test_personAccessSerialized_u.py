"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessSerialized
    target = PersonAccessTarget()
    mothers = (PersonAccessSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationEvent",
        "event": "person access serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access serialized event",
        "classDescription": "class contained all basic information/functinality of a person access serialized event"
    }
