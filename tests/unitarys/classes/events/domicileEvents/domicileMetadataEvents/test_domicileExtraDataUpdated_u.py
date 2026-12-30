"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileExtraDataUpdated
    target = DomicileTarget()
    mothers = (DomicileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "domicileMetadataEvent",
        "event": "domicile extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile extra data updated event",
        "classDescription": "class contained all basic information/functinality of a domicile extra data updated event"
    }