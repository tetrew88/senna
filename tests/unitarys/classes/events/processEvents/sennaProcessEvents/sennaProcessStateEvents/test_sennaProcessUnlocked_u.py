"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessUnlocked
    target = SennaProcessTarget()
    mothers = (ProcessUnlocked, SennaProcessStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaProcessStateEvent",
        "event": "senna process unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process unlocked event",
        "classDescription": "class contained all basic information/functinality of a senna process unlocked event"
    }
