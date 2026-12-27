"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerModificationDenied
    target = NetworkServerTarget()
    mothers = (NetworkServerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "networkServerStateEvent",
        "event": "network server modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of network server modification denied event",
        "classDescription": "class contained all basic information/functinality of a network server modification denied event"
    }
