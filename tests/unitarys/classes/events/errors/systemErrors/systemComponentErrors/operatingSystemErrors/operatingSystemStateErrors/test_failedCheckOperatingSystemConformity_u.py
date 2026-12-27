"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedCheckOperatingSystemConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckOperatingSystemConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckOperatingSystemConformity
    target = OperatingSystemTarget()
    mothers = (FailedCheckSystemComponentConformity, OperatingSystemStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateError",
        "event": "failed check operating system conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check operating system conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check operating system conformity error"
    }
