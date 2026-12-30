"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTimeToLiveResetted
    target = ElementStorageTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ElementStorageTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an element storage time to live resetted event"
    }