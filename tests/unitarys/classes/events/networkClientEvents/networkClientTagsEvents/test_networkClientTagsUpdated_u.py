"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTagsUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "networkClientTagsEvent",
        "event": "network client tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client tags updated event",
        "classDescription": "class contained all basic information/functinality of a network client tags updated event"
    }
