"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTimeToLiveUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage time to live updated event",
        "classDescription": "class contained all basic information/functinality of an element storage time to live updated event"
    }