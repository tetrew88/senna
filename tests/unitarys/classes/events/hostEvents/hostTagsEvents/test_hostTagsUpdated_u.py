"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostTagsUpdated
    target = HostTarget()
    mothers = (HostTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "hostTagsEvent",
        "event": "host tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host tags updated event",
        "classDescription": "class contained all basic information/functinality of a host tags updated event"
    }
