"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientAccessEvent
    target = NetworkClientTarget()
    mothers = (ClassAccessEvent, NetworkClientEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkClientAccessEvent",
        "event": "network client access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client access event",
        "classDescription": "class contained all basic information/functinality of a network client access event"
    }
