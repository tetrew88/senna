"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerSaved
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "elementManagerStorageEvent",
        "event": "element manager saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager saved event",
        "classDescription": "class contained all basic information/functinality of an element manager saved event"
    }