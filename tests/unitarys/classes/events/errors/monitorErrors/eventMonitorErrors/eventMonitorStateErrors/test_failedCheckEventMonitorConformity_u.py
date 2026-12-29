"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedCheckEventMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEventMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEventMonitorConformity
    target = EventMonitorTarget()
    mothers = (FailedCheckMonitorConformity, EventMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateError",
        "event": "failed check event monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check event monitor conformity error"
    }
