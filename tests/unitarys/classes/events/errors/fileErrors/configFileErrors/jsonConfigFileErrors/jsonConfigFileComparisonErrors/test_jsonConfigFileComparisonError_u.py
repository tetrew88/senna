"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileComparisonErrors.jsonConfigFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonConfigFileComparisonError
    target = JsonConfigFileTarget()
    mothers = (JsonFileComparisonError, ConfigFileComparisonError, JsonConfigFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonConfigFileComparisonError",
        "event": "json config file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json config file comparison error",
        "classDescription": "class contained all basic information/functinality of all json config file comparison error of the core"
    }
