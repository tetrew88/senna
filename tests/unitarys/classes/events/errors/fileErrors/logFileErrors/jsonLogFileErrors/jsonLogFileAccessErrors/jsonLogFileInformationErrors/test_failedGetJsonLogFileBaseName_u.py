"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileBaseName
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileBaseName, FailedGetLogFileBaseName, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file base name error"
    }
