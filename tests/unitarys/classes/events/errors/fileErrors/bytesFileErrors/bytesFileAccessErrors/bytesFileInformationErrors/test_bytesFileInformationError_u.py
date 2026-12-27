"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.bytesFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileInformationError
    target = BytesFileTarget()
    mothers = (FileInformationError, BytesFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesFileInformationError",
        "event": "bytes file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file information error",
        "classDescription": "class contained all basic information/functinality of a bytes file information error"
    }
