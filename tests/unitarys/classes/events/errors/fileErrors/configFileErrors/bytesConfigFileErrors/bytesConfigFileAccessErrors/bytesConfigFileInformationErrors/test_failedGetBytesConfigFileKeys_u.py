"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileKeys
    target = BytesConfigFileTarget()
    mothers = (FailedGetConfigFileKeys, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file keys error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file keys error"
    }
