"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.incompatibleSecretKeyFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSecretKeyFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSecretKeyFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSecretKeyFileComparison
    target = SecretKeyFileTarget()
    mothers = (IncompatibleFileComparison, SecretKeyFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonError",
        "event": "incompatible secret key file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible secret key file comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible secret key file comparison error"
    }
