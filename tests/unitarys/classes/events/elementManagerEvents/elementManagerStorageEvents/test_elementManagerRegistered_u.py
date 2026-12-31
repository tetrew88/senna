"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerRegistered
    target = ElementManagerTarget()
    mothers = (ElementManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "elementManagerStorageEvent",
        "event": "element manager registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager registered event",
        "classDescription": "class contained all basic information/functinality of an element manager registered event"
    }