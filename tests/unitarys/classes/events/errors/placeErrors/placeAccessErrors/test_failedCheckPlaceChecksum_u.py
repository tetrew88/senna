"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedCheckPlaceChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPlaceChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPlaceChecksum
    target = PlaceTarget()
    mothers = (PlaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeAccessError",
        "event": "failed check place checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check place checksum error"
    }