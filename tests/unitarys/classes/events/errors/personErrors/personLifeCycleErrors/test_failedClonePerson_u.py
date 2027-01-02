"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedClonePerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedClonePerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedClonePerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedClonePerson
    target = PersonTarget()
    mothers = (PersonLifeCycleError,)
    defaultValues = {
        "eventType": "personLifeCycleError",
        "event": "failed clone person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone person error",
        "classDescription": "class contained all basic information/functinality of a failed clone person error"
    }
