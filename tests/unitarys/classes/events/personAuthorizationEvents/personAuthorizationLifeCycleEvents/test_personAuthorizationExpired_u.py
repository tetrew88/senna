"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationExpired
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization expired event",
        "classDescription": "class contained all basic information/functinality of a person authorization expired event"
    }
