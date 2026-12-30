"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoom
    target = RoomTarget()
    mothers = (FailedUpdatePlace, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed update room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room error",
        "classDescription": "class contained all basic information/functinality of a failed update room error"
    }