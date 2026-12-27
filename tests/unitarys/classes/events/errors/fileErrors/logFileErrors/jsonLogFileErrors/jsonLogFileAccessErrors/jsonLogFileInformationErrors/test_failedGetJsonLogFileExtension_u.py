"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileExtension
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileExtension, FailedGetLogFileExtension, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file extension error"
    }
