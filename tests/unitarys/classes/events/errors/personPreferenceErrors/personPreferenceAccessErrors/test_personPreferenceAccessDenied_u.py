"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceAccessDenied
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personPreferenceAccessError",
        "event": "person preference access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of person preference access denied error",
        "classDescription": "class contained all basic information/functinality of a person preference access denied error"
    }
