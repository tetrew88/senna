"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTagAdded
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "networkClientTagsEvent",
        "event": "network client tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client tag added event",
        "classDescription": "class contained all basic information/functinality of a network client tag added event"
    }
