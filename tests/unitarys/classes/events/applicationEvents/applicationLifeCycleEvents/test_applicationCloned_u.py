"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCloned import *
from tests.commons.commonOperationTests_u import *

class Test_applicationCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ApplicationCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ApplicationCloned
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "applicationLifeCycleEvent",
        "event": "application cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application cloned event",
        "classDescription": "class contained all basic information/functinality of an application cloned event"
    }
