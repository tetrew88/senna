"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCloned import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ElementStorageCloned
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "elementStorageLifeCycleEvent",
        "event": "element storage cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage cloned event",
        "classDescription": "class contained all basic information/functinality of an element storage cloned event"
    }