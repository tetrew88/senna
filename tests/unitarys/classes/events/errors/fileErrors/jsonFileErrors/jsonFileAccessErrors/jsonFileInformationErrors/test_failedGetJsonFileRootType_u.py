"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileRootType import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileRootType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileRootType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileRootType
    target = JsonFileTarget()
    mothers = (JsonFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file root type",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file root type error",
        "classDescription": "class contained all basic information/functinality of a failed get json file root type error"
    }
