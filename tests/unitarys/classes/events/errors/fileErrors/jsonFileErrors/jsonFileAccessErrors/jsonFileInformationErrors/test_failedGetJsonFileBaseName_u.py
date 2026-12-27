"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileBaseName
    target = JsonFileTarget()
    mothers = (FailedGetFileBaseName, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get json file base name error"
    }
