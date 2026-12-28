"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationDescriptionUpdated
    target = ApplicationTarget()
    mothers = (ApplicationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "applicationMetadataEvent",
        "event": "application description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application description updated event",
        "classDescription": "class contained all basic information/functinality of an application description updated event"
    }
