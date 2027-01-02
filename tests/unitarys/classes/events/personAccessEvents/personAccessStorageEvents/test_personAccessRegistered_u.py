"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessRegistered
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personAccessStorageEvent",
        "event": "person access registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access registered event",
        "classDescription": "class contained all basic information/functinality of a person access registered event"
    }
