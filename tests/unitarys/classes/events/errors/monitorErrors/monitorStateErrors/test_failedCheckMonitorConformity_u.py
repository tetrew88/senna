"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedCheckMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMonitorConformity
    target = MonitorTarget()
    mothers = (MonitorStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "monitorStateError",
        "event": "failed check monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check monitor conformity error"
    }
