"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessCloned import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PersonAccessCloned
    target = PersonAccessTarget()
    mothers = (PersonAccessLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access cloned event",
        "classDescription": "class contained all basic information/functinality of a person access cloned event"
    }
