"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceSaved
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personPreferenceStorageEvent",
        "event": "person preference saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference saved event",
        "classDescription": "class contained all basic information/functinality of a person preference saved event"
    }
