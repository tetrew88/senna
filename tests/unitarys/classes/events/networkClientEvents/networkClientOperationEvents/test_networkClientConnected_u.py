"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientConnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientConnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientConnected
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationEvent,)
    defaultValues = {
        "networkClientAction": "connect",
        "eventType": "networkClientOperationEvent",
        "event": "network client connected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client connected event",
        "classDescription": "class contained all basic information/functinality of a network client connected event"
    }
