"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageRegistered
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "elementStorageStorageEvent",
        "event": "element storage registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage registered event",
        "classDescription": "class contained all basic information/functinality of an element storage registered event"
    }