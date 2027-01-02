"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeComparisonErrors.graphicThemeComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = GraphicThemeComparisonError
    target = GraphicThemeTarget()
    mothers = (ClassComparisonError, GraphicThemeError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonError",
        "event": "graphic theme comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of graphic theme comparison error",
        "classDescription": "class contained all basic information/functinality of all graphic theme comparison error of the core"
    }
