"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileModificationDatetime
    target = EncryptedFileTarget()
    mothers = (FailedGetFileModificationDatetime, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file modification datetime error"
    }
