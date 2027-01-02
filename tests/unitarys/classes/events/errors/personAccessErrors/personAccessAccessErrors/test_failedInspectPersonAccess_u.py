"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedInspectPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAccessAccessError",
        "event": "failed inspect person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect person access error",
        "classDescription": "class contained all basic information/functinality of a failed inspect person access error"
    }
