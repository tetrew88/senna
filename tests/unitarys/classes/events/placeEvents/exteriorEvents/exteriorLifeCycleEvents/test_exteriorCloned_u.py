"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_exteriorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ExteriorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ExteriorCloned
    target = ExteriorTarget()
    mothers = (PlaceCloned, ExteriorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior cloned event",
        "classDescription": "class contained all basic information/functinality of an exterior cloned event"
    }