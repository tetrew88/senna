"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTimeToLiveUpdated
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "interfaceLifeCycleEvent",
        "event": "interface time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface time to live updated event",
        "classDescription": "class contained all basic information/functinality of an interface time to live updated event"
    }
