"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostActivated
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateEvent",
        "event": "host activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host activated event",
        "classDescription": "class contained all basic information/functinality of a host activated event"
    }
