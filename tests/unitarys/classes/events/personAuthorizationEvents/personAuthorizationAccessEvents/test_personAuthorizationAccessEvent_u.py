"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationAccessEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassAccessEvent, PersonAuthorizationEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAuthorizationAccessEvent",
        "event": "person authorization access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization access event",
        "classDescription": "class contained all basic information/functinality of a person authorization access event"
    }
