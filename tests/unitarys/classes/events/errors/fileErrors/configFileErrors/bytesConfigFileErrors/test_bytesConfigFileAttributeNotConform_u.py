"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileAttributeNotConform
    target = BytesConfigFileTarget()
    mothers = (BytesFileAttributeNotConform, ConfigFileAttributeNotConform, BytesConfigFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "bytesConfigFileError",
        "event": "bytes config file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of bytes config file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a bytes config file attribute not conform error"
    }
