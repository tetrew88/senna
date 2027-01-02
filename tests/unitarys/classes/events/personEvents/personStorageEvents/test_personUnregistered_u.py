"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonUnregistered
    target = PersonTarget()
    mothers = (PersonStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personStorageEvent",
        "event": "person unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person unregistered event",
        "classDescription": "class contained all basic information/functinality of a person unregistered event"
    }
