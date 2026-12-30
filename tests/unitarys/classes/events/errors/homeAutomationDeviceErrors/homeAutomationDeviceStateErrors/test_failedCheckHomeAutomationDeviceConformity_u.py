"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.failedCheckHomeAutomationDeviceConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceConformity
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateError",
        "event": "failed check home automation device conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device conformity error"
    }
