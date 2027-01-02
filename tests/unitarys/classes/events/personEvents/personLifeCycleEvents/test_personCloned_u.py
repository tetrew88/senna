"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCloned import *
from tests.commons.commonOperationTests_u import *

class Test_personCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PersonCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PersonCloned
    target = PersonTarget()
    mothers = (PersonLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "personLifeCycleEvent",
        "event": "person cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person cloned event",
        "classDescription": "class contained all basic information/functinality of a person cloned event"
    }
