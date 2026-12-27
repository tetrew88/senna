"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStopped
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationEvent,)
    defaultValues = {
        "networkClientAction": "stop",
        "eventType": "networkClientOperationEvent",
        "event": "network client stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client stopped event",
        "classDescription": "class contained all basic information/functinality of a network client stopped event"
    }
