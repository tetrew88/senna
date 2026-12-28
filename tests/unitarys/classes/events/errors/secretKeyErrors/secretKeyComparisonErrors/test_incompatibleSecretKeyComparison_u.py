"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.incompatibleSecretKeyComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSecretKeyComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSecretKeyComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSecretKeyComparison
    target = SecretKeyTarget()
    mothers = (SecretKeyComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonError",
        "event": "incompatible secret key comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible secret key comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible secret key comparison error"
    }
