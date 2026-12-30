"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageLifeCycleEvent
    target = ElementStorageTarget()
    mothers = (ClassLifeCycleEvent, ElementStorageEvent)
    defaultValues = {
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage life cycle event",
        "classDescription": "class contained all basic information/functinality of an element storage life cycle event"
    }