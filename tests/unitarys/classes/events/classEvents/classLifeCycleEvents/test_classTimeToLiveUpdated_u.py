"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassTimeToLiveUpdated
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "classLifeCycleEvent",
        "event": "class time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class time to live updated event",
        "classDescription": "class contained all basic information/functinality of a class time to live updated event"
    }
