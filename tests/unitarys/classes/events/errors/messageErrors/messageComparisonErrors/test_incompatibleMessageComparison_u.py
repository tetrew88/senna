"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.incompatibleMessageComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleMessageComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleMessageComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleMessageComparison
    target = MessageTarget()
    mothers = (MessageComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonError",
        "event": "incompatible message comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible message comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible message comparison error"
    }
