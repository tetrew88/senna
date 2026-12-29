"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedCheckApplicationMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckApplicationMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckApplicationMonitorConformity
    target = ApplicationMonitorTarget()
    mothers = (FailedCheckProcessMonitorConformity, ApplicationMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationMonitorStateError",
        "event": "failed check application monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check application monitor conformity error"
    }
