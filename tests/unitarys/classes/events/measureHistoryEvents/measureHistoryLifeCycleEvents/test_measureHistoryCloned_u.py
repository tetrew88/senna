"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCloned import *
from tests.commons.commonOperationTests_u import *

class Test_measureHistoryCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = MeasureHistoryCloned
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history cloned event",
        "classDescription": "class contained all basic information/functinality of a measure history cloned event"
    }
