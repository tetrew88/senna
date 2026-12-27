"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessActivated
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateEvent",
        "event": "process activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process activated event",
        "classDescription": "class contained all basic information/functinality of a process activated event"
    }
