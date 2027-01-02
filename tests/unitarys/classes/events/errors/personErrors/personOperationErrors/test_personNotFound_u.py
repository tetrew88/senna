"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_personNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonNotFound
    target = PersonTarget()
    mothers = (PersonOperationError,)
    defaultValues = {
        "personAction": "search",
        "eventType": "personOperationError",
        "event": "person not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of person not found error",
        "classDescription": "class contained all basic information/functinality of a person not found error"
    }
