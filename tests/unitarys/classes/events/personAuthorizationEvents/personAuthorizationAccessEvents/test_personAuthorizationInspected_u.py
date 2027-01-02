"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationInspected
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAuthorizationAccessEvent",
        "event": "person authorization inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization inspected event",
        "classDescription": "class contained all basic information/functinality of a person authorization inspected event"
    }
