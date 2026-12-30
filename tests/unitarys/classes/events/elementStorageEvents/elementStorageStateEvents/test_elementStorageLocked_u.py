"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageLocked
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateEvent",
        "event": "element storage locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage locked event",
        "classDescription": "class contained all basic information/functinality of an element storage locked event"
    }