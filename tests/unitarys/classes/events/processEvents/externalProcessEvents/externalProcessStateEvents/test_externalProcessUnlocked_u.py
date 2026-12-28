"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStateEvents.externalProcessUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessUnlocked
    target = ExternalProcessTarget()
    mothers = (ProcessUnlocked, ExternalProcessStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateEvent",
        "event": "external process unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process unlocked event",
        "classDescription": "class contained all basic information/functinality of an external process unlocked event"
    }
