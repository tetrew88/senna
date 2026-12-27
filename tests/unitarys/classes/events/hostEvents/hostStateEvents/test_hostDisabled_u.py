"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostDisabled
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateEvent",
        "event": "host disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host disabled event",
        "classDescription": "class contained all basic information/functinality of a host disabled event"
    }
