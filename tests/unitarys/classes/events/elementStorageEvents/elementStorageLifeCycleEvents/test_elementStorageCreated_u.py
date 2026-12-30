"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageCreated
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage created event",
        "classDescription": "class contained all basic information/functinality of an element storage created event"
    }