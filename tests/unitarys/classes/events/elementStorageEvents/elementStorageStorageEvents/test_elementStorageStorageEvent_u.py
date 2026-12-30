"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageStorageEvent
    target = ElementStorageTarget()
    mothers = (ClassStorageEvent, ElementStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "elementStorageStorageEvent",
        "event": "element storage storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage storage event",
        "classDescription": "class contained all basic information/functinality of an element storage storage event"
    }