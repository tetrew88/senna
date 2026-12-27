"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileLifeCycleError
    target = BytesFileTarget()
    mothers = (FileLifeCycleError, BytesFileError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "bytes file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file life cycle error",
        "classDescription": "class contained all basic information/functinality of all bytes file life cycle error of the core"
    }
