"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.bytesLogFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileStorageError
    target = BytesLogFileTarget()
    mothers = (BytesFileStorageError, LogFileStorageError, BytesLogFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "bytesLogFileStorageError",
        "event": "bytes log file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file storage error",
        "classDescription": "class contained all basic information/functinality of all bytes log file storage error of the core"
    }
