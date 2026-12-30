"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckRoomDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRoomDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckRoomDiff
    target = RoomTarget()
    mothers = (FailedCheckPlaceDiff, RoomComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonError",
        "event": "failed check room diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check room diff error",
        "classDescription": "class contained all basic information/functinality of a failed check room diff error"
    }