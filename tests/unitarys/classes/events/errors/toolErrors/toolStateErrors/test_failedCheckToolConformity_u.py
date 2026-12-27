"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedCheckToolConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckToolConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckToolConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckToolConformity
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateError",
        "event": "failed check tool conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check tool conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check tool conformity error"
    }
