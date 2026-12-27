"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientCreated
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client created event",
        "classDescription": "class contained all basic information/functinality of a network client created event"
    }
