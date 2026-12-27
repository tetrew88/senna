"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostModificationDenied
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "hostStateEvent",
        "event": "host modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of host modification denied event",
        "classDescription": "class contained all basic information/functinality of a host modification denied event"
    }
