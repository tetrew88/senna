"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStateChanged
    target = SennaProcessTarget()
    mothers = (ProcessStateChanged, SennaProcessStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process state changed event",
        "classDescription": "class contained all basic information/functinality of a senna process state changed event"
    }
