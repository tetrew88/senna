"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTagsUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "networkServerTagsEvent",
        "event": "network server tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server tags updated event",
        "classDescription": "class contained all basic information/functinality of a network server tags updated event"
    }
