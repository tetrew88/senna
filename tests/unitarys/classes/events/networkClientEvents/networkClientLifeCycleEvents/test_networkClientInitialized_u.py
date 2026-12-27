"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientInitialized
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client initialized event",
        "classDescription": "class contained all basic information/functinality of a network client initialized event"
    }
