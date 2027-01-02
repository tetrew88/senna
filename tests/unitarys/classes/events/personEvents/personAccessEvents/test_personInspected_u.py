"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_personInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonInspected
    target = PersonTarget()
    mothers = (PersonAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAccessEvent",
        "event": "person inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person inspected event",
        "classDescription": "class contained all basic information/functinality of a person inspected event"
    }
