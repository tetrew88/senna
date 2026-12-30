"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomComparisonErrors.roomComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_roomComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the RoomComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = RoomComparisonError
    target = RoomTarget()
    mothers = (PlaceComparisonError, RoomError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "roomComparisonError",
        "event": "room comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room comparison error",
        "classDescription": "class contained all basic information/functinality of all room comparison error of the core"
    }