"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageUnregistered
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "elementStorageStorageEvent",
        "event": "element storage unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage unregistered event",
        "classDescription": "class contained all basic information/functinality of an element storage unregistered event"
    }