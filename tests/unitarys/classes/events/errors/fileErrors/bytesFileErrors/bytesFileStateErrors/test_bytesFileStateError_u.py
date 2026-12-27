"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileStateError
    target = BytesFileTarget()
    mothers = (FileStateError, BytesFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesFileStateError",
        "event": "bytes file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file state error",
        "classDescription": "class contained all basic information/functinality of all bytes file state error of the core"
    }
