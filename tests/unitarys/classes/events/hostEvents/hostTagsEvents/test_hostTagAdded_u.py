"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTagAdded
    target = HostTarget()
    mothers = (HostTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "hostTagsEvent",
        "event": "host tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host tag added event",
        "classDescription": "class contained all basic information/functinality of a host tag added event"
    }
