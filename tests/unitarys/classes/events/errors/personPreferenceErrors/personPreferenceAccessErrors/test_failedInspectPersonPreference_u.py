"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedInspectPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personPreferenceAccessError",
        "event": "failed inspect person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect person preference error",
        "classDescription": "class contained all basic information/functinality of a failed inspect person preference error"
    }
