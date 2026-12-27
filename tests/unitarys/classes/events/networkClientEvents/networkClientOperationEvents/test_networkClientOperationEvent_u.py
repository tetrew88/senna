"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientOperationEvent
    target = NetworkClientTarget()
    mothers = (NetworkClientEvent,)
    defaultValues = {
        "networkClientAction": "",
        "eventType": "networkClientOperationEvent",
        "event": "network client operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client operation event",
        "classDescription": "class contained all basic information/functinality of all network client operation event of the core"
    }
