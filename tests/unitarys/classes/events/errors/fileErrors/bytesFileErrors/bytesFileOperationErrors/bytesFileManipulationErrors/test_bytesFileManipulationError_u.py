"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.bytesFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileManipulationError
    target = BytesFileTarget()
    mothers = (FileManipulationError, BytesFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesFileManipulationError",
        "event": "bytes file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file manipulation error",
        "classDescription": "class contained all basic information/functinality of all bytes file manipulation error of the core"
    }
