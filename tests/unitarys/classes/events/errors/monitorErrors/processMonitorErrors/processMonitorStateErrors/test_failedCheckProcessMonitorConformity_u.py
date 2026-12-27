"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedCheckProcessMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessMonitorConformity
    target = ProcessMonitorTarget()
    mothers = (FailedCheckMonitorConformity, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateError",
        "event": "failed check process monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check process monitor conformity error"
    }
