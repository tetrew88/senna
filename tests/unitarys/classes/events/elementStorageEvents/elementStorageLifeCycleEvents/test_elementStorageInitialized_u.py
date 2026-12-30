"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageInitialized
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage initialized event",
        "classDescription": "class contained all basic information/functinality of an element storage initialized event"
    }