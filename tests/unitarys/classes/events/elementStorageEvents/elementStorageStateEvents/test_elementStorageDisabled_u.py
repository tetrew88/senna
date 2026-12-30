"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageDisabled
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateEvent",
        "event": "element storage disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage disabled event",
        "classDescription": "class contained all basic information/functinality of an element storage disabled event"
    }