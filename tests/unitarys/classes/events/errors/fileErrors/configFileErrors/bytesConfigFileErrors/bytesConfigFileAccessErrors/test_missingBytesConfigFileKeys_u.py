"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.missingBytesConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_missingBytesConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MissingBytesConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MissingBytesConfigFileKeys
    target = BytesConfigFileTarget()
    mothers = (MissingConfigFileKeys, BytesConfigFileAccessError)
    defaultValues = {
        "missingKeys": [],
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileAccessError",
        "event": "missing bytes config file keys",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of missing bytes config file keys error",
        "classDescription": "class contained all basic information/functinality of a missing bytes config file keys error"
    }
