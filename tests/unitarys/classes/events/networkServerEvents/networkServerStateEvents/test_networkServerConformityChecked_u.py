"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerConformityChecked
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateEvent",
        "event": "network server conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server conformity checked event",
        "classDescription": "class contained all basic information/functinality of a network server conformity checked event"
    }
