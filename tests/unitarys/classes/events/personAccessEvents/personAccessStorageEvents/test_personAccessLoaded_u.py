"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessLoaded
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personAccessStorageEvent",
        "event": "person access loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access loaded event",
        "classDescription": "class contained all basic information/functinality of a person access loaded event"
    }
