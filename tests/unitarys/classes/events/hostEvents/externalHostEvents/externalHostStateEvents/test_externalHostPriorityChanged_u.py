"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostPriorityChanged
    target = ExternalHostTarget()
    mothers = (HostPriorityChanged, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "externalHostStateEvent",
        "event": "external host priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host priority changed event",
        "classDescription": "class contained all basic information/functinality of an external host priority changed event"
    }
