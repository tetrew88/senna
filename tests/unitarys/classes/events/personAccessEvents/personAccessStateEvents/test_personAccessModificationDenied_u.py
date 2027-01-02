"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessModificationDenied
    target = PersonAccessTarget()
    mothers = (PersonAccessStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "personAccessStateEvent",
        "event": "person access modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of person access modification denied event",
        "classDescription": "class contained all basic information/functinality of a person access modification denied event"
    }
