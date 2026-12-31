"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.failedCheckPlaceMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPlaceMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPlaceMonitorChecksum
    target = PlaceMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, PlaceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeMonitorAccessError",
        "event": "failed check place monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check place monitor checksum error"
    }