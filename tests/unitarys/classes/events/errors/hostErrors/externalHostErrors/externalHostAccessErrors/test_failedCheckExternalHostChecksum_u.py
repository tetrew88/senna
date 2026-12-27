"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedCheckExternalHostChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExternalHostChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalHostChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExternalHostChecksum
    target = ExternalHostTarget()
    mothers = (FailedCheckHostChecksum, ExternalHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalHostAccessError",
        "event": "failed check external host checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external host checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check external host checksum error"
    }
