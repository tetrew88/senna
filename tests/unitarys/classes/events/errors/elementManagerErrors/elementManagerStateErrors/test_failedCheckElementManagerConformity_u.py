"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedCheckElementManagerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckElementManagerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementManagerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckElementManagerConformity
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateError",
        "event": "failed check element manager conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element manager conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check element manager conformity error"
    }