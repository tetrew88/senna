"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationSourceNameUpdated
    target = ApplicationTarget()
    mothers = (ApplicationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "applicationMetadataEvent",
        "event": "application source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application source name updated event",
        "classDescription": "class contained all basic information/functinality of an application source name updated event"
    }
