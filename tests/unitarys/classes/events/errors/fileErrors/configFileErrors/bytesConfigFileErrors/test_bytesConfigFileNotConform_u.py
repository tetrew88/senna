"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileNotConform
    target = BytesConfigFileTarget()
    mothers = (BytesFileNotConform, ConfigFileNotConform, BytesConfigFileError)
    defaultValues = {
        "eventType": "bytesConfigFileError",
        "event": "bytes config file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of bytes config file not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes config file not conform error"
    }
