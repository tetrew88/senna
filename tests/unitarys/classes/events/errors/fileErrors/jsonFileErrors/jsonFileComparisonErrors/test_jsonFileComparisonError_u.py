"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.jsonFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonFileComparisonError
    target = JsonFileTarget()
    mothers = (FileComparisonError, JsonFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonError",
        "event": "json file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file comparison error",
        "classDescription": "class contained all basic information/functinality of all json file comparison error of the core"
    }
