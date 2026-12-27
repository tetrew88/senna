"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileExtension
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileExtension, FailedGetConfigFileExtension, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file extension error"
    }
