"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileError
    target = BytesFileTarget()
    mothers = (BytesFileEvent, FileError)
    defaultValues = {
        "eventType": "bytesFileError",
        "event": "bytes file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file error",
        "classDescription": "class contained all basic information/functinality of all bytes file error of the core"
    }
