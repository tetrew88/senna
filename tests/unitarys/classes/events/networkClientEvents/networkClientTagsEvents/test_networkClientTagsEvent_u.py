"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTagsEvent
    target = NetworkClientTarget()
    mothers = (ClassTagsEvent, NetworkClientEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkClientTagsEvent",
        "event": "network client tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client tags event",
        "classDescription": "class contained all basic information/functinality of a network client tags event"
    }
