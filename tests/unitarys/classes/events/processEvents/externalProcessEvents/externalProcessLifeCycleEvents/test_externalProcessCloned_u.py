"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCloned import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ExternalProcessCloned
    target = ExternalProcessTarget()
    mothers = (ProcessCloned, ExternalProcessLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "externalProcessLifeCycleEvent",
        "event": "external process cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process cloned event",
        "classDescription": "class contained all basic information/functinality of an external process cloned event"
    }
