"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessModificationDenied
    target = SennaProcessTarget()
    mothers = (ProcessModificationDenied, SennaProcessStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of senna process modification denied event",
        "classDescription": "class contained all basic information/functinality of a senna process modification denied event"
    }
