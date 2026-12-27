"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedCheckBytesConfigFileConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBytesConfigFileConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesConfigFileConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBytesConfigFileConformity
    target = BytesConfigFileTarget()
    mothers = (FailedCheckBytesFileConformity, FailedCheckConfigFileConformity, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateError",
        "event": "failed check bytes config file conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes config file conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes config file conformity error"
    }
