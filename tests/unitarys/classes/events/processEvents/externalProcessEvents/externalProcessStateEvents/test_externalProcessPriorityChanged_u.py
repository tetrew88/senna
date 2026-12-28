"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessPriorityChanged
    target = ExternalProcessTarget()
    mothers = (ProcessPriorityChanged, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "externalProcessStateEvent",
        "event": "external process priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process priority changed event",
        "classDescription": "class contained all basic information/functinality of an external process priority changed event"
    }
