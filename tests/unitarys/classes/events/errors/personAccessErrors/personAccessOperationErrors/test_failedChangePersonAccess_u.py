"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.failedChangePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationError,)
    defaultValues = {
        "changedPersonAccessInformation": "",
        "changedPersonAccessState": "",
        "personAccessAction": "changeAccess",
        "eventType": "personAccessOperationError",
        "event": "failed change person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person access error",
        "classDescription": "class contained all basic information/functinality of a failed change person access error"
    }
