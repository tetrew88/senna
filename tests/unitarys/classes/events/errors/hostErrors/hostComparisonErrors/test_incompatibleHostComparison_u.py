"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.incompatibleHostComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHostComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHostComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHostComparison
    target = HostTarget()
    mothers = (HostComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonError",
        "event": "incompatible host comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible host comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible host comparison error"
    }
