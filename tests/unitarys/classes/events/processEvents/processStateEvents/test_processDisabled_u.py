"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_processDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessDisabled
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateEvent",
        "event": "process disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process disabled event",
        "classDescription": "class contained all basic information/functinality of a process disabled event"
    }
