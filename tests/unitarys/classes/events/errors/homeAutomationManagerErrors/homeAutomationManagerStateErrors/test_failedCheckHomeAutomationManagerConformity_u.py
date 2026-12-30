"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedCheckHomeAutomationManagerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationManagerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationManagerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationManagerConformity
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed check home automation manager conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation manager conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation manager conformity error"
    }