"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedCreatePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePerson
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed create person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create person error",
        "classDescription": "class contained all basic information/functinality of a failed create person error"
    }
