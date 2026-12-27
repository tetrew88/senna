"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileLength import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileLength_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileLength

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileLength
    target = JsonFileTarget()
    mothers = (JsonFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file length",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file length error",
        "classDescription": "class contained all basic information/functinality of a failed get json file length error"
    }
