"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageExpired
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage expired event",
        "classDescription": "class contained all basic information/functinality of an element storage expired event"
    }