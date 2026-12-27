"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientInspected
    target = NetworkClientTarget()
    mothers = (NetworkClientAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "networkClientAccessEvent",
        "event": "network client inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client inspected event",
        "classDescription": "class contained all basic information/functinality of a network client inspected event"
    }
