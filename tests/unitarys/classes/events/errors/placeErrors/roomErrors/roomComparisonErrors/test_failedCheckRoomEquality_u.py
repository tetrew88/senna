"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.failedCheckRoomEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckRoomEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRoomEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckRoomEquality
    target = RoomTarget()
    mothers = (FailedCheckPlaceEquality, RoomComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonError",
        "event": "failed check room equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check room equality error",
        "classDescription": "class contained all basic information/functinality of a failed check room equality error"
    }