"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessInspected
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAccessAccessEvent",
        "event": "person access inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access inspected event",
        "classDescription": "class contained all basic information/functinality of a person access inspected event"
    }
