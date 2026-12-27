"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileComparisonErrors.bytesConfigFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BytesConfigFileComparisonError
    target = BytesConfigFileTarget()
    mothers = (BytesFileComparisonError, ConfigFileComparisonError, BytesConfigFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonError",
        "event": "bytes config file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file comparison error",
        "classDescription": "class contained all basic information/functinality of all bytes config file comparison error of the core"
    }
