"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.fileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_fileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FileComparisonError
    target = FileTarget()
    mothers = (ClassComparisonError, FileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonError",
        "event": "file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file comparison error",
        "classDescription": "class contained all basic information/functinality of all file comparison error of the core"
    }
