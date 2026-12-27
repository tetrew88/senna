"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientDisabled
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateEvent",
        "event": "network client disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client disabled event",
        "classDescription": "class contained all basic information/functinality of a network client disabled event"
    }
