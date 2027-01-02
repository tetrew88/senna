"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.incompatibleGraphicThemeComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleGraphicThemeComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleGraphicThemeComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleGraphicThemeComparison
    target = GraphicThemeTarget()
    mothers = (GraphicThemeComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonError",
        "event": "incompatible graphic theme comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible graphic theme comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible graphic theme comparison error"
    }
