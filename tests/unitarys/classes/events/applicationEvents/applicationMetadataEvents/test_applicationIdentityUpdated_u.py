"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationIdentityUpdated
    target = ApplicationTarget()
    mothers = (ApplicationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "applicationMetadataEvent",
        "event": "application identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application identity updated event",
        "classDescription": "class contained all basic information/functinality of an application identity updated event"
    }
