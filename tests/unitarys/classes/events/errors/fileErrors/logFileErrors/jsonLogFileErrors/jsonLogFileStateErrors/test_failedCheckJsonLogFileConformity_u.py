"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedCheckJsonLogFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileConformity
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileConformity, FailedCheckLogFileConformity, JsonLogFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonLogFileStateError",
        "event": "failed check json log file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file conformity error"
    }
