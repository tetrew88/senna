"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCloneBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedCloneBytesFile, FailedCloneConfigFile, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed clone bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed clone bytes config file error"
    }
