"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationCreated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization created event",
        "classDescription": "class contained all basic information/functinality of a person authorization created event"
    }
