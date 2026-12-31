"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerStorageEvent
    target = ElementManagerTarget()
    mothers = (ClassStorageEvent, ElementManagerEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "elementManagerStorageEvent",
        "event": "element manager storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager storage event",
        "classDescription": "class contained all basic information/functinality of an element manager storage event"
    }