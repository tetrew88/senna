"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetLogFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetLogFileModificationDatetime
    target = LogFileTarget()
    mothers = (FailedGetFileModificationDatetime, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "failed get log file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get log file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get log file modification datetime error"
    }
