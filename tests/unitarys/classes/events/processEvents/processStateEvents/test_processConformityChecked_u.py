"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessConformityChecked
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateEvent",
        "event": "process conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process conformity checked event",
        "classDescription": "class contained all basic information/functinality of a process conformity checked event"
    }
