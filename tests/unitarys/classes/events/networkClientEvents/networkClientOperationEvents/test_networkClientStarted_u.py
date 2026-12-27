"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStarted
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationEvent,)
    defaultValues = {
        "networkClientAction": "start",
        "eventType": "networkClientOperationEvent",
        "event": "network client started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client started event",
        "classDescription": "class contained all basic information/functinality of a network client started event"
    }
