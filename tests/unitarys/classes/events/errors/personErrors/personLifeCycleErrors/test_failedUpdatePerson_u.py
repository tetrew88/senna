"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePerson
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed update person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person error",
        "classDescription": "class contained all basic information/functinality of a failed update person error"
    }
