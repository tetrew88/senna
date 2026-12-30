"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.incompatibleRoomComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleRoomComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleRoomComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleRoomComparison
    target = RoomTarget()
    mothers = (IncompatiblePlaceComparison, RoomComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonError",
        "event": "incompatible room comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible room comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible room comparison error"
    }