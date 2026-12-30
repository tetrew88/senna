"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.failedInspectRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectRoom
    target = RoomTarget()
    mothers = (FailedInspectPlace, RoomAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "roomAccessError",
        "event": "failed inspect room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect room error",
        "classDescription": "class contained all basic information/functinality of a failed inspect room error"
    }