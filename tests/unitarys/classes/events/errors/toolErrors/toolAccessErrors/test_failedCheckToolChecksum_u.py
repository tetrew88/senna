"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedCheckToolChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckToolChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckToolChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckToolChecksum
    target = ToolTarget()
    mothers = (ToolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "toolAccessError",
        "event": "failed check tool checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check tool checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check tool checksum error"
    }
