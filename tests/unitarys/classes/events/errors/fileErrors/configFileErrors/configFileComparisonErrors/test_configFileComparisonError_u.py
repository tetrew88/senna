"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileComparisonErrors.configFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_configFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ConfigFileComparisonError
    target = ConfigFileTarget()
    mothers = (FileComparisonError, ConfigFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "configFileComparisonError",
        "event": "config file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of config file comparison error",
        "classDescription": "class contained all basic information/functinality of all config file comparison error of the core"
    }
