"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedCheckModMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckModMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckModMonitorConformity
    target = ModMonitorTarget()
    mothers = (FailedCheckMonitorConformity, ModMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateError",
        "event": "failed check mod monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check mod monitor conformity error"
    }
