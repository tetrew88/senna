"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostModificationDenied
    target = SennaHostTarget()
    mothers = (HostModificationDenied, SennaHostStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "sennaHostStateEvent",
        "event": "senna host modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of senna host modification denied event",
        "classDescription": "class contained all basic information/functinality of a senna host modification denied event"
    }
