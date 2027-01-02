"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessRefused
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationError,)
    defaultValues = {
        "refusedPersonAccessInformation": "",
        "refusedPersonName": "",
        "personAccessAction": "check",
        "eventType": "personAccessOperationError",
        "event": "person access refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person access refused error",
        "classDescription": "class contained all basic information/functinality of a person access refused error"
    }
