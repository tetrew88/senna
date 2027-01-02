"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_personLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonLoaded
    target = PersonTarget()
    mothers = (PersonStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personStorageEvent",
        "event": "person loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person loaded event",
        "classDescription": "class contained all basic information/functinality of a person loaded event"
    }
