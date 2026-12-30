"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage updated event",
        "classDescription": "class contained all basic information/functinality of an element storage updated event"
    }