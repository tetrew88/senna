"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.logFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileStorageError
    target = LogFileTarget()
    mothers = (FileStorageError, LogFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "logFileStorageError",
        "event": "log file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file storage error",
        "classDescription": "class contained all basic information/functinality of all log file storage error of the core"
    }
