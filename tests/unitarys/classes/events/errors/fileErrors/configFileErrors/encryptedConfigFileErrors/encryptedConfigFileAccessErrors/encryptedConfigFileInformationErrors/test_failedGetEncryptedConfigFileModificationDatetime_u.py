"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileModificationDatetime
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileModificationDatetime, FailedGetConfigFileModificationDatetime, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file modification datetime error"
    }
