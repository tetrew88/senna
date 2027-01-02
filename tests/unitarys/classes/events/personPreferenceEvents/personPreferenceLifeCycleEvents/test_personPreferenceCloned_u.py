"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCloned import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PersonPreferenceCloned
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference cloned event",
        "classDescription": "class contained all basic information/functinality of a person preference cloned event"
    }
