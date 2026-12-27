"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedCheckSystemMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemMonitorConformity
    target = SystemMonitorTarget()
    mothers = (FailedCheckMonitorConformity, SystemMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateError",
        "event": "failed check system monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check system monitor conformity error"
    }
