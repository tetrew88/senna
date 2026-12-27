"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonFileModificationDatetime
    target = JsonFileTarget()
    mothers = (FailedGetFileModificationDatetime, JsonFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonFileInformationError",
        "event": "failed get json file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json file modification datetime error"
    }
