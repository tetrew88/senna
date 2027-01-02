"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessUnregistered
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personAccessStorageEvent",
        "event": "person access unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access unregistered event",
        "classDescription": "class contained all basic information/functinality of a person access unregistered event"
    }
