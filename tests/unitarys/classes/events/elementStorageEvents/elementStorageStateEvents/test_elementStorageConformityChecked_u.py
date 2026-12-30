"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageConformityChecked
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateEvent",
        "event": "element storage conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage conformity checked event",
        "classDescription": "class contained all basic information/functinality of an element storage conformity checked event"
    }