"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageAccessEvent
    target = ElementStorageTarget()
    mothers = (ClassAccessEvent, ElementStorageEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementStorageAccessEvent",
        "event": "element storage access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage access event",
        "classDescription": "class contained all basic information/functinality of an element storage access event"
    }