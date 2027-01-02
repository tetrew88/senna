"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedInspectPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPerson
    target = PersonTarget()
    mothers = (PersonAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAccessError",
        "event": "failed inspect person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect person error",
        "classDescription": "class contained all basic information/functinality of a failed inspect person error"
    }
