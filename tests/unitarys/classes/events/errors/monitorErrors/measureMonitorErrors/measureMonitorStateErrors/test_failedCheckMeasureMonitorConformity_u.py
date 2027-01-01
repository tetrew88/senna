"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedCheckMeasureMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMeasureMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMeasureMonitorConformity
    target = MeasureMonitorTarget()
    mothers = (FailedCheckMonitorConformity, MeasureMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateError",
        "event": "failed check measure monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check measure monitor conformity error"
    }