"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageModificationDenied
    target = ElementStorageTarget()
    mothers = (ElementStorageStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "elementStorageStateEvent",
        "event": "element storage modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of element storage modification denied event",
        "classDescription": "class contained all basic information/functinality of an element storage modification denied event"
    }