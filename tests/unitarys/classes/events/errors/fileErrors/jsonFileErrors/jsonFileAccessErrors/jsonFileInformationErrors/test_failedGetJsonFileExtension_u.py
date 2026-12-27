"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileExtension
    target = JsonFileTarget()
    mothers = (FailedGetFileExtension, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get json file extension error"
    }
