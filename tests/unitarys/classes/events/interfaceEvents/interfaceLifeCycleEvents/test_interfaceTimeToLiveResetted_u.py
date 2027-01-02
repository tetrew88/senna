"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTimeToLiveResetted
    target = InterfaceTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (InterfaceTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an interface time to live resetted event"
    }
