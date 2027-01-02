"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonModificationDenied
    target = PersonTarget()
    mothers = (PersonStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "personStateEvent",
        "event": "person modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of person modification denied event",
        "classDescription": "class contained all basic information/functinality of a person modification denied event"
    }
