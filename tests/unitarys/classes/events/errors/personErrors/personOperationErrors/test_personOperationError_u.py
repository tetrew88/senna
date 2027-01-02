"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonOperationError
    target = PersonTarget()
    mothers = (PersonOperationEvent, PersonError)
    defaultValues = {
        "personAction": "",
        "eventType": "personOperationError",
        "event": "person operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person operation error",
        "classDescription": "class contained all basic information/functinality of all person operation error of the core"
    }
