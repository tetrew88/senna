"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostExtraDataUpdated
    target = ExternalHostTarget()
    mothers = (HostExtraDataUpdated, ExternalHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "externalHostMetadataEvent",
        "event": "external host extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host extra data updated event",
        "classDescription": "class contained all basic information/functinality of an external host extra data updated event"
    }
