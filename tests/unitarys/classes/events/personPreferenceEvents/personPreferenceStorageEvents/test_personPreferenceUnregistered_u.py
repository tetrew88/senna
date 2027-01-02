"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceUnregistered
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personPreferenceStorageEvent",
        "event": "person preference unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference unregistered event",
        "classDescription": "class contained all basic information/functinality of a person preference unregistered event"
    }
