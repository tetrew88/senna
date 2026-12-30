"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageOpened
    target = ElementStorageTarget()
    mothers = (ElementStorageOperationEvent,)
    defaultValues = {
        "elementStorageAction": "open",
        "eventType": "elementStorageOperationEvent",
        "event": "element storage opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage opened event",
        "classDescription": "class contained all basic information/functinality of an element storage opened event"
    }