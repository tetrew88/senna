"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetJsonConfigFileRootType_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetJsonConfigFileRootType
    target = JsonConfigFileTarget()
    mothers = (FailedGetJsonFileRootType, FailedGetConfigFileFormat, JsonConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "jsonConfigFileInformationError",
        "event": "failed get json config file root type",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get json config file root type error",
        "classDescription": "class contained all basic information/functinality of a failed get json config file root type error"
    }
