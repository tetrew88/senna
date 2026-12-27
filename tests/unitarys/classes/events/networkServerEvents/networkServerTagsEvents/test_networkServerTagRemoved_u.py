"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTagRemoved
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "networkServerTagsEvent",
        "event": "network server tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server tag removed event",
        "classDescription": "class contained all basic information/functinality of a network server tag removed event"
    }
