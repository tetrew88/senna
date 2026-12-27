"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCloned import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ExternalHostCloned
    target = ExternalHostTarget()
    mothers = (HostCloned, ExternalHostLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host cloned event",
        "classDescription": "class contained all basic information/functinality of an external host cloned event"
    }
