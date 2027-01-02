"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessSaved
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personAccessStorageEvent",
        "event": "person access saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access saved event",
        "classDescription": "class contained all basic information/functinality of a person access saved event"
    }
