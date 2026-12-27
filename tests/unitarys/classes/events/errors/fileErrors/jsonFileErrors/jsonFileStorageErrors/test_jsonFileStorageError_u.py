"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.jsonFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileStorageError
    target = JsonFileTarget()
    mothers = (FileStorageError, JsonFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonFileStorageError",
        "event": "json file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file storage error",
        "classDescription": "class contained all basic information/functinality of all json file storage error of the core"
    }
