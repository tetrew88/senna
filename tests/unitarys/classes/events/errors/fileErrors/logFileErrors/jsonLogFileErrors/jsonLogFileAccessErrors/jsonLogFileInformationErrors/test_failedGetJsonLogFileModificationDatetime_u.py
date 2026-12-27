"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonLogFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonLogFileModificationDatetime
    target = JsonLogFileTarget()
    mothers = (FailedGetJsonFileModificationDatetime, FailedGetLogFileModificationDatetime, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonLogFileInformationError",
        "event": "failed get json log file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json log file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json log file modification datetime error"
    }
