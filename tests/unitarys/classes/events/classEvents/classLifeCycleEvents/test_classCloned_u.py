"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *
from tests.commons.commonOperationTests_u import *

class Test_classCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ClassCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ClassCloned
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "classLifeCycleEvent",
        "event": "class cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class cloned event",
        "classDescription": "class contained all basic information/functinality of a class cloned event"
    }
