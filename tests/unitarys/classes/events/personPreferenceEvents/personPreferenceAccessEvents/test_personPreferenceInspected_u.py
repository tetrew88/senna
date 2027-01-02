"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceInspected
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personPreferenceAccessEvent",
        "event": "person preference inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference inspected event",
        "classDescription": "class contained all basic information/functinality of a person preference inspected event"
    }
