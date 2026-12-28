"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessPriorityChanged
    target = SennaProcessTarget()
    mothers = (ProcessPriorityChanged, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process priority changed event",
        "classDescription": "class contained all basic information/functinality of a senna process priority changed event"
    }
