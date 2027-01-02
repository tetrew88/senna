"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceRegistered
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personPreferenceStorageEvent",
        "event": "person preference registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference registered event",
        "classDescription": "class contained all basic information/functinality of a person preference registered event"
    }
