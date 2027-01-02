"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonSaved
    target = PersonTarget()
    mothers = (PersonStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personStorageEvent",
        "event": "person saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person saved event",
        "classDescription": "class contained all basic information/functinality of a person saved event"
    }
