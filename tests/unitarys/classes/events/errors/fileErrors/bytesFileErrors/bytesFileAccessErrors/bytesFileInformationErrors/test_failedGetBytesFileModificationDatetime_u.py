"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileModificationDatetime
    target = BytesFileTarget()
    mothers = (FailedGetFileModificationDatetime, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file modification datetime error"
    }
