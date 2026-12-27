"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedInspectBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectBytesFile
    target = BytesFileTarget()
    mothers = (FailedInspectFile, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "bytesFileAccessError",
        "event": "failed inspect bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect bytes file error"
    }
