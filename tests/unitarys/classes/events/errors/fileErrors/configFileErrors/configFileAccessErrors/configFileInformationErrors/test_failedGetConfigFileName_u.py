"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetConfigFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetConfigFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetConfigFileName
    target = ConfigFileTarget()
    mothers = (FailedGetFileName, ConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "configFileInformationError",
        "event": "failed get config file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get config file name error",
        "classDescription": "class contained all basic information/functinality of a failed get config file name error"
    }
