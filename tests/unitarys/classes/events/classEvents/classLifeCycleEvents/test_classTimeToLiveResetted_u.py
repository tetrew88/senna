"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTimeToLiveResetted
    target = MainClassTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ClassTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "classLifeCycleEvent",
        "event": "class time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a class time to live resetted event"
    }
