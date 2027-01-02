"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessEvent
    target = PersonTarget()
    mothers = (ClassAccessEvent, PersonEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessEvent",
        "event": "person access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access event",
        "classDescription": "class contained all basic information/functinality of a person access event"
    }
