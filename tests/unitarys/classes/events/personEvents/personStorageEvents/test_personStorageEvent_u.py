"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonStorageEvent
    target = PersonTarget()
    mothers = (ClassStorageEvent, PersonEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personStorageEvent",
        "event": "person storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person storage event",
        "classDescription": "class contained all basic information/functinality of a person storage event"
    }
