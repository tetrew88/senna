"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileExpiredError
    target = BytesFileTarget()
    mothers = (FileExpiredError, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "bytes file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of bytes file expired error",
        "classDescription": "class contained all basic information/functinality of a bytes file expired error"
    }
