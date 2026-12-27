"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostDescriptionUpdated
    target = ExternalHostTarget()
    mothers = (HostDescriptionUpdated, ExternalHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "externalHostMetadataEvent",
        "event": "external host description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host description updated event",
        "classDescription": "class contained all basic information/functinality of an external host description updated event"
    }
