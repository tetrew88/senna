"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileModificationDatetime
    target = ConfigFileTarget()
    mothers = (FailedGetFileModificationDatetime, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get config file modification datetime error"
    }
