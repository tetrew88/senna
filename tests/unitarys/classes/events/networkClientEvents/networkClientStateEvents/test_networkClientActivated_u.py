"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientActivated
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateEvent",
        "event": "network client activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client activated event",
        "classDescription": "class contained all basic information/functinality of a network client activated event"
    }
