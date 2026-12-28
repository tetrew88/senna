"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStateChanged
    target = ExternalProcessTarget()
    mothers = (ProcessStateChanged, ExternalProcessStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalProcessStateEvent",
        "event": "external process state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process state changed event",
        "classDescription": "class contained all basic information/functinality of an external process state changed event"
    }
