"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostAccessEvent
    target = ExternalHostTarget()
    mothers = (HostAccessEvent, ExternalHostEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "externalHostAccessEvent",
        "event": "external host access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host access event",
        "classDescription": "class contained all basic information/functinality of an external host access event"
    }
