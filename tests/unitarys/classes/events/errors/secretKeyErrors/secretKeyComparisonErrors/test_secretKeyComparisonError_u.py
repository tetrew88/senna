"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.secretKeyComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SecretKeyComparisonError
    target = SecretKeyTarget()
    mothers = (ClassComparisonError, SecretKeyError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonError",
        "event": "secret key comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key comparison error",
        "classDescription": "class contained all basic information/functinality of all secret key comparison error of the core"
    }
