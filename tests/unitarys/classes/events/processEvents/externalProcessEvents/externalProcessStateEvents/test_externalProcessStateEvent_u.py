"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStateEvent
    target = ExternalProcessTarget()
    mothers = (ProcessStateEvent, ExternalProcessEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalProcessStateEvent",
        "event": "external process state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process state event",
        "classDescription": "class contained all basic information/functinality of an external process state event"
    }
