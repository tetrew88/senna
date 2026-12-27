"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTagsEvent
    target = HostTarget()
    mothers = (ClassTagsEvent, HostEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "hostTagsEvent",
        "event": "host tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host tags event",
        "classDescription": "class contained all basic information/functinality of a host tags event"
    }
