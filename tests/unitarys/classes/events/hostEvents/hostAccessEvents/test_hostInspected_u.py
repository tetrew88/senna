"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostAccessEvents.hostInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostInspected
    target = HostTarget()
    mothers = (HostAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "hostAccessEvent",
        "event": "host inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host inspected event",
        "classDescription": "class contained all basic information/functinality of a host inspected event"
    }
