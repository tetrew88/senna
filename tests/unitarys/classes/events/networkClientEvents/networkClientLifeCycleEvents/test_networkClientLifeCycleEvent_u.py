"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientLifeCycleEvent
    target = NetworkClientTarget()
    mothers = (ClassLifeCycleEvent, NetworkClientEvent)
    defaultValues = {
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client life cycle event",
        "classDescription": "class contained all basic information/functinality of a network client life cycle event"
    }
