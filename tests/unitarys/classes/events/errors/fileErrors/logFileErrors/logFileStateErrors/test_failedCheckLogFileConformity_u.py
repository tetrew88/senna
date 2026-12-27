"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedCheckLogFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileConformity
    target = LogFileTarget()
    mothers = (FailedCheckFileConformity, LogFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "logFileStateError",
        "event": "failed check log file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check log file conformity error"
    }
