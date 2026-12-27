"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientEvent
    target = NetworkClientTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "networkClientEvent",
        "event": "network client event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client event",
        "classDescription": "class contained all basic information/functinality of all network client event of the core"
    }
