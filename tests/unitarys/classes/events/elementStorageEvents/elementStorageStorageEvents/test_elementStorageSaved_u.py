"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageSaved
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "elementStorageStorageEvent",
        "event": "element storage saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage saved event",
        "classDescription": "class contained all basic information/functinality of an element storage saved event"
    }