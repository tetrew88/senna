"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTagRemoved
    target = HostTarget()
    mothers = (HostTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "hostTagsEvent",
        "event": "host tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host tag removed event",
        "classDescription": "class contained all basic information/functinality of a host tag removed event"
    }
