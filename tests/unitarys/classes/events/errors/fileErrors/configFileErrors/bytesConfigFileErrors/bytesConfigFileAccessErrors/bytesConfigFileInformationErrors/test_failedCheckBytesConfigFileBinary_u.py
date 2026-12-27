"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileBinary import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileBinary_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileBinary

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileBinary
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileBinary, BytesConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "bytesConfigFileInformationError",
        "event": "failed check bytes config file binary",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file binary error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file binary error"
    }
