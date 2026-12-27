"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTagAdded
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "networkServerTagsEvent",
        "event": "network server tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server tag added event",
        "classDescription": "class contained all basic information/functinality of a network server tag added event"
    }
