"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedCheckPersonPreferenceConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonPreferenceConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonPreferenceConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonPreferenceConformity
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateError",
        "event": "failed check person preference conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person preference conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check person preference conformity error"
    }
