"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesFileExtension
    target = BytesFileTarget()
    mothers = (FailedGetFileExtension, BytesFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "failed get bytes file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes file extension error"
    }
