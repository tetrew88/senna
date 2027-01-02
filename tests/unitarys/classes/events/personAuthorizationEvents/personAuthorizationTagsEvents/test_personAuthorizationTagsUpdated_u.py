"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationTagsUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "personAuthorizationTagsEvent",
        "event": "person authorization tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization tags updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization tags updated event"
    }
