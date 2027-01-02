"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationLoaded
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personAuthorizationStorageEvent",
        "event": "person authorization loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization loaded event",
        "classDescription": "class contained all basic information/functinality of a person authorization loaded event"
    }
