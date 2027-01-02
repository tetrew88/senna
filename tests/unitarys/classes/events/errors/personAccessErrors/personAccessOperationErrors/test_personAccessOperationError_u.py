"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessOperationError
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationEvent, PersonAccessError)
    defaultValues = {
        "personAccessAction": "",
        "eventType": "personAccessOperationError",
        "event": "person access operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access operation error",
        "classDescription": "class contained all basic information/functinality of all person access operation error of the core"
    }
