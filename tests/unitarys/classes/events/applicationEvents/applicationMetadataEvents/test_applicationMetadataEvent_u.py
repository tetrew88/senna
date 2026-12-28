"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMetadataEvent
    target = ApplicationTarget()
    mothers = (ClassMetadataEvent, ApplicationEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "applicationMetadataEvent",
        "event": "application metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application metadata event",
        "classDescription": "class contained all basic information/functinality of an application metadata event"
    }
