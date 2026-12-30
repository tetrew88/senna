"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageActivated
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateEvent",
        "event": "element storage activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage activated event",
        "classDescription": "class contained all basic information/functinality of an element storage activated event"
    }