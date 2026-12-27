"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileExpiredError
    target = BytesConfigFileTarget()
    mothers = (BytesFileExpiredError, ConfigFileExpiredError, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "bytes config file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of bytes config file expired error",
        "classDescription": "class contained all basic information/functinality of a bytes config file expired error"
    }
