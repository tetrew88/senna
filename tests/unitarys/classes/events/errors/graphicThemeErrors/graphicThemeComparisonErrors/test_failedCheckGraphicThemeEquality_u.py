"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.failedCheckGraphicThemeEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckGraphicThemeEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckGraphicThemeEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckGraphicThemeEquality
    target = GraphicThemeTarget()
    mothers = (GraphicThemeComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonError",
        "event": "failed check graphic theme equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check graphic theme equality error",
        "classDescription": "class contained all basic information/functinality of a failed check graphic theme equality error"
    }
