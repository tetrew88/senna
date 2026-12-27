"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileReadOnlyError
    target = BytesFileTarget()
    mothers = (FileReadOnlyError, BytesFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateError",
        "event": "bytes file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes file read only error",
        "classDescription": "class contained all basic information/functinality of a bytes file read only error"
    }
