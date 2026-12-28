"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessLocked
    target = ExternalProcessTarget()
    mothers = (ProcessLocked, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateEvent",
        "event": "external process locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process locked event",
        "classDescription": "class contained all basic information/functinality of an external process locked event"
    }
