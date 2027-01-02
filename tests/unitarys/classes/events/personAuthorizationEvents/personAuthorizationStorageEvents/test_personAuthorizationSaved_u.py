"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationSaved
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personAuthorizationStorageEvent",
        "event": "person authorization saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization saved event",
        "classDescription": "class contained all basic information/functinality of a person authorization saved event"
    }
