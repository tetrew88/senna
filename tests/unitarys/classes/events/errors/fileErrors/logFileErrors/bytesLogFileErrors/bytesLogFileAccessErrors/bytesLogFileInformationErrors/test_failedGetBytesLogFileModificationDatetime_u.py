"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileModificationDatetime
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileModificationDatetime, FailedGetLogFileModificationDatetime, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file modification datetime error"
    }
