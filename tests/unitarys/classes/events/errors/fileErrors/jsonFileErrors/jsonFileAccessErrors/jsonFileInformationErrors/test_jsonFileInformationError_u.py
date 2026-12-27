"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.jsonFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileInformationError
    target = JsonFileTarget()
    mothers = (FileInformationError, JsonFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "json file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json file information error",
        "classDescription": "class contained all basic information/functinality of a json file information error"
    }
