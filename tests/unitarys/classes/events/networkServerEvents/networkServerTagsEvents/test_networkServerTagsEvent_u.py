"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTagsEvent
    target = NetworkServerTarget()
    mothers = (ClassTagsEvent, NetworkServerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkServerTagsEvent",
        "event": "network server tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server tags event",
        "classDescription": "class contained all basic information/functinality of a network server tags event"
    }
