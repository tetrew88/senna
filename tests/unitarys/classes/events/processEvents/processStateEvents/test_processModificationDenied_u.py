"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessModificationDenied
    target = ProcessTarget()
    mothers = (ProcessStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "processStateEvent",
        "event": "process modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of process modification denied event",
        "classDescription": "class contained all basic information/functinality of a process modification denied event"
    }
