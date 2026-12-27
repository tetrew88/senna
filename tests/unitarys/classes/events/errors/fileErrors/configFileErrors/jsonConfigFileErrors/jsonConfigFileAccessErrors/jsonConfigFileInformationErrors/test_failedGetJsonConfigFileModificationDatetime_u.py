"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileModificationDatetime
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileModificationDatetime, FailedGetConfigFileModificationDatetime, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file modification datetime error"
    }
