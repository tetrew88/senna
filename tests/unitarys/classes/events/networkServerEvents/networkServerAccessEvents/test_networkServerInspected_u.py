"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerInspected
    target = NetworkServerTarget()
    mothers = (NetworkServerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkServerAccessEvent",
        "event": "network server inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server inspected event",
        "classDescription": "class contained all basic information/functinality of a network server inspected event"
    }
