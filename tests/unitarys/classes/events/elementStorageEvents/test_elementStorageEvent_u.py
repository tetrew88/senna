"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageEvent
    target = ElementStorageTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "elementStorageEvent",
        "event": "element storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage event",
        "classDescription": "class contained all basic information/functinality of all element storage event of the core"
    }