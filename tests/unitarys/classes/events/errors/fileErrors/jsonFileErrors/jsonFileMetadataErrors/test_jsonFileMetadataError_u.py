"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.jsonFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileMetadataError
    target = JsonFileTarget()
    mothers = (FileMetadataError, JsonFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonFileMetadataError",
        "event": "json file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file metadata error",
        "classDescription": "class contained all basic information/functinality of all json file metadata error of the core"
    }
