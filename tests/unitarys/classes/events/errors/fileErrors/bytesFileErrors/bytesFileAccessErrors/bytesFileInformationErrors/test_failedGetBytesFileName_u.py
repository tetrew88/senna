"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileName
    target = BytesFileTarget()
    mothers = (FailedGetFileName, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file name error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file name error"
    }
