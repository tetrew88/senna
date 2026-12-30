"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStateErrors.failedCheckHomeAutomationDeviceMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorConformity
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedCheckMonitorConformity, HomeAutomationDeviceMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceMonitorStateError",
        "event": "failed check home automation device monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device monitor conformity error"
    }
