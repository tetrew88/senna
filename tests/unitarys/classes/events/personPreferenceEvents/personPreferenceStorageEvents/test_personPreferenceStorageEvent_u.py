"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceStorageEvent
    target = PersonPreferenceTarget()
    mothers = (ClassStorageEvent, PersonPreferenceEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personPreferenceStorageEvent",
        "event": "person preference storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference storage event",
        "classDescription": "class contained all basic information/functinality of a person preference storage event"
    }
