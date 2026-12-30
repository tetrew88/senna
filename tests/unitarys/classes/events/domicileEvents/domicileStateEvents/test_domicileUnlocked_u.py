"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileUnlocked
    target = DomicileTarget()
    mothers = (DomicileStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateEvent",
        "event": "domicile unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile unlocked event",
        "classDescription": "class contained all basic information/functinality of a domicile unlocked event"
    }