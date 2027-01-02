"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessAlreadyExists
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationError,)
    defaultValues = {
        "personAccessAction": "create",
        "eventType": "personAccessOperationError",
        "event": "person access already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person access already exists error",
        "classDescription": "class contained all basic information/functinality of a person access already exists error"
    }
