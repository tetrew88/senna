"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientDisconnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientDisconnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientDisconnected
    target = NetworkClientTarget()
    mothers = (NetworkClientOperationEvent,)
    defaultValues = {
        "networkClientAction": "disconnect",
        "eventType": "networkClientOperationEvent",
        "event": "network client disconnected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client disconnected event",
        "classDescription": "class contained all basic information/functinality of a network client disconnected event"
    }
