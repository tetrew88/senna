"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostConformityChecked
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateEvent",
        "event": "host conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host conformity checked event",
        "classDescription": "class contained all basic information/functinality of a host conformity checked event"
    }
