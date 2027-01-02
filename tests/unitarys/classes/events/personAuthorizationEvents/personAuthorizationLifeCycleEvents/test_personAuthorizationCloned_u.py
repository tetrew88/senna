"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationCloned import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PersonAuthorizationCloned
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization cloned event",
        "classDescription": "class contained all basic information/functinality of a person authorization cloned event"
    }
