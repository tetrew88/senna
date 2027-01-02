"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization updated event"
    }
