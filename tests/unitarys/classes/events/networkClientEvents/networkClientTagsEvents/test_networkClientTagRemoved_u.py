"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTagRemoved
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "networkClientTagsEvent",
        "event": "network client tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client tag removed event",
        "classDescription": "class contained all basic information/functinality of a network client tag removed event"
    }
