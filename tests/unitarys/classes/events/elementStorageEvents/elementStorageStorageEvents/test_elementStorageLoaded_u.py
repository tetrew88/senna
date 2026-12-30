"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageLoaded
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "elementStorageStorageEvent",
        "event": "element storage loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage loaded event",
        "classDescription": "class contained all basic information/functinality of an element storage loaded event"
    }