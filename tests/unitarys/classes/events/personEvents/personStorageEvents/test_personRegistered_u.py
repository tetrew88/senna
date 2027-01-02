"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonRegistered
    target = PersonTarget()
    mothers = (PersonStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personStorageEvent",
        "event": "person registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person registered event",
        "classDescription": "class contained all basic information/functinality of a person registered event"
    }
