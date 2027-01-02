"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceAccessError
    target = PersonPreferenceTarget()
    mothers = (ClassAccessError, PersonPreferenceError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personPreferenceAccessError",
        "event": "person preference access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person preference access error",
        "classDescription": "class contained all basic information/functinality of all person preference access error of the core"
    }
