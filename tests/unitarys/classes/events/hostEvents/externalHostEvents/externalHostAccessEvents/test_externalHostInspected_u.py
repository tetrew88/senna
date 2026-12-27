"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostInspected
    target = ExternalHostTarget()
    mothers = (HostInspected, ExternalHostAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "externalHostAccessEvent",
        "event": "external host inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host inspected event",
        "classDescription": "class contained all basic information/functinality of an external host inspected event"
    }
