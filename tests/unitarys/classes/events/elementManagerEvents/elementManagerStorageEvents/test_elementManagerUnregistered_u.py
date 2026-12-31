"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerUnregistered
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "elementManagerStorageEvent",
        "event": "element manager unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager unregistered event",
        "classDescription": "class contained all basic information/functinality of an element manager unregistered event"
    }