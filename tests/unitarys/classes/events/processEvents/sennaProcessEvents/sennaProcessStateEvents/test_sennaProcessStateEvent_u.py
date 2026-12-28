"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStateEvent
    target = SennaProcessTarget()
    mothers = (ProcessStateEvent, SennaProcessEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process state event",
        "classDescription": "class contained all basic information/functinality of a senna process state event"
    }
