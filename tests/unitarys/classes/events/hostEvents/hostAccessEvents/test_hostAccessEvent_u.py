"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostAccessEvent
    target = HostTarget()
    mothers = (ClassAccessEvent, HostEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "hostAccessEvent",
        "event": "host access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host access event",
        "classDescription": "class contained all basic information/functinality of a host access event"
    }
