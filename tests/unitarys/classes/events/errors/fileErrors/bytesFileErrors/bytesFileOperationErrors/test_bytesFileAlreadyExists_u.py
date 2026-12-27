"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileAlreadyExists
    target = BytesFileTarget()
    mothers = (FileAlreadyExists, BytesFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileOperationError",
        "event": "bytes file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes file already exists error",
        "classDescription": "class contained all basic information/functinality of a bytes file already exists error"
    }
