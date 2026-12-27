"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedGetBytesLogFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesLogFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesLogFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesLogFileExtension
    target = BytesLogFileTarget()
    mothers = (FailedGetBytesFileExtension, FailedGetLogFileExtension, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "failed get bytes log file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes log file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes log file extension error"
    }
