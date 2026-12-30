"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.failedCheckHomeAutomationDeviceValueConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceValueConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceValueConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceValueConformity
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateError",
        "event": "failed check home automation device value conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device value conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device value conformity error"
    }
