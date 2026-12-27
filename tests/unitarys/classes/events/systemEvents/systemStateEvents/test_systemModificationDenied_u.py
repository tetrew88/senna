"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemModificationDenied
    target = SystemTarget()
    mothers = (SystemStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "systemStateEvent",
        "event": "system modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of system modification denied event",
        "classDescription": "class contained all basic information/functinality of a system modification denied event"
    }
