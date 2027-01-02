"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessStorageEvent
    target = PersonAccessTarget()
    mothers = (ClassStorageEvent, PersonAccessEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personAccessStorageEvent",
        "event": "person access storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access storage event",
        "classDescription": "class contained all basic information/functinality of a person access storage event"
    }
