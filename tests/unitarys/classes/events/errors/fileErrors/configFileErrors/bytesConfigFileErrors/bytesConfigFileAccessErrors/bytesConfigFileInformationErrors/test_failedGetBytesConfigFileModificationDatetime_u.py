"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetBytesConfigFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetBytesConfigFileModificationDatetime
    target = BytesConfigFileTarget()
    mothers = (FailedGetBytesFileModificationDatetime, FailedGetConfigFileModificationDatetime, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed get bytes config file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get bytes config file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get bytes config file modification datetime error"
    }
