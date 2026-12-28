"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessLocked
    target = SennaProcessTarget()
    mothers = (ProcessLocked, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process locked event",
        "classDescription": "class contained all basic information/functinality of a senna process locked event"
    }
