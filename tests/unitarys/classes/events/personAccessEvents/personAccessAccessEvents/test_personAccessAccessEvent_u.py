"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessAccessEvent
    target = PersonAccessTarget()
    mothers = (ClassAccessEvent, PersonAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessAccessEvent",
        "event": "person access access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access access event",
        "classDescription": "class contained all basic information/functinality of a person access access event"
    }
