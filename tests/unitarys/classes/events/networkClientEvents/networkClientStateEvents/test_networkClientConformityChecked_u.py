"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientConformityChecked
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkClientStateEvent",
        "event": "network client conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client conformity checked event",
        "classDescription": "class contained all basic information/functinality of a network client conformity checked event"
    }
