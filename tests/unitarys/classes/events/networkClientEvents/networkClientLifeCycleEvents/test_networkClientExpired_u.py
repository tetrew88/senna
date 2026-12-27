"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientExpired
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client expired event",
        "classDescription": "class contained all basic information/functinality of a network client expired event"
    }
