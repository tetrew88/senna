"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedCheckExteriorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckExteriorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExteriorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckExteriorChecksum
    target = ExteriorTarget()
    mothers = (FailedCheckPlaceChecksum, ExteriorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "exteriorAccessError",
        "event": "failed check exterior checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check exterior checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check exterior checksum error"
    }