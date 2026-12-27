"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientLocked
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateEvent",
        "event": "network client locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client locked event",
        "classDescription": "class contained all basic information/functinality of a network client locked event"
    }
