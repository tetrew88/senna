"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceLoaded
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personPreferenceStorageEvent",
        "event": "person preference loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference loaded event",
        "classDescription": "class contained all basic information/functinality of a person preference loaded event"
    }
