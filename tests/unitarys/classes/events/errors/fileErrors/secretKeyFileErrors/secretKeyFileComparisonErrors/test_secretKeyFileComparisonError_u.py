"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.secretKeyFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_secretKeyFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SecretKeyFileComparisonError
    target = SecretKeyFileTarget()
    mothers = (FileComparisonError, SecretKeyFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonError",
        "event": "secret key file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file comparison error",
        "classDescription": "class contained all basic information/functinality of all secret key file comparison error of the core"
    }
