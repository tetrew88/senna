"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAlreadyExists
    target = PersonTarget()
    mothers = (PersonOperationError,)
    defaultValues = {
        "personAction": "create",
        "eventType": "personOperationError",
        "event": "person already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person already exists error",
        "classDescription": "class contained all basic information/functinality of a person already exists error"
    }
