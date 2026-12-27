"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client updated event",
        "classDescription": "class contained all basic information/functinality of a network client updated event"
    }
