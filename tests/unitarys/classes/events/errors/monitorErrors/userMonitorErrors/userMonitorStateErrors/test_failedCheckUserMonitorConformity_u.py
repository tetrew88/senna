"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedCheckUserMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserMonitorConformity
    target = UserMonitorTarget()
    mothers = (FailedCheckMonitorConformity, UserMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateError",
        "event": "failed check user monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check user monitor conformity error"
    }
