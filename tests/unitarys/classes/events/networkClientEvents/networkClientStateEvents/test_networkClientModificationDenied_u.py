"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientModificationDenied
    target = NetworkClientTarget()
    mothers = (NetworkClientStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "networkClientStateEvent",
        "event": "network client modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of network client modification denied event",
        "classDescription": "class contained all basic information/functinality of a network client modification denied event"
    }
