"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerAccessEvent
    target = NetworkServerTarget()
    mothers = (ClassAccessEvent, NetworkServerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "networkServerAccessEvent",
        "event": "network server access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server access event",
        "classDescription": "class contained all basic information/functinality of a network server access event"
    }
