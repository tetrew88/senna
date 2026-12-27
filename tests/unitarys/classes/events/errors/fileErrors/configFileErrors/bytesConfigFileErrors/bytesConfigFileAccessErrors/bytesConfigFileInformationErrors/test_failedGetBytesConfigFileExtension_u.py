"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileExtension
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileExtension, FailedGetConfigFileExtension, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file extension error"
    }
