"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedCheckExternalProcessChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExternalProcessChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalProcessChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExternalProcessChecksum
    target = ExternalProcessTarget()
    mothers = (FailedCheckProcessChecksum, ExternalProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "externalProcessAccessError",
        "event": "failed check external process checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external process checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check external process checksum error"
    }
