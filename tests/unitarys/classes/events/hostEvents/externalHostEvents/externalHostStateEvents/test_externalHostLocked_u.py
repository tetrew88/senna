"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLocked
    target = ExternalHostTarget()
    mothers = (HostLocked, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateEvent",
        "event": "external host locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host locked event",
        "classDescription": "class contained all basic information/functinality of an external host locked event"
    }
