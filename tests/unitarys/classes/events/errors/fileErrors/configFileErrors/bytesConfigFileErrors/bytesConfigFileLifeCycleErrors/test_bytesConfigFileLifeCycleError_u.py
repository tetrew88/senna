"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileLifeCycleError
    target = BytesConfigFileTarget()
    mothers = (BytesFileLifeCycleError, ConfigFileLifeCycleError, BytesConfigFileError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "bytes config file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file life cycle error",
        "classDescription": "class contained all basic information/functinality of all bytes config file life cycle error of the core"
    }
