"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileName
    target = EncryptedFileTarget()
    mothers = (FailedGetFileName, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file name error"
    }
