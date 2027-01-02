"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.failedChangePersonInformation import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonInformation_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonInformation

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonInformation
    target = PersonTarget()
    mothers = (PersonOperationError,)
    defaultValues = {
        "changedPersonInformation": "",
        "changedPersonInformationState": "",
        "personAction": "changeInformation",
        "eventType": "personOperationError",
        "event": "failed change person information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person information error",
        "classDescription": "class contained all basic information/functinality of a failed change person information error"
    }
