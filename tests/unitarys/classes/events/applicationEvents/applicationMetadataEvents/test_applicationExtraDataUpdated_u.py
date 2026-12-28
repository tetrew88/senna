"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationExtraDataUpdated
    target = ApplicationTarget()
    mothers = (ApplicationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "applicationMetadataEvent",
        "event": "application extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application extra data updated event",
        "classDescription": "class contained all basic information/functinality of an application extra data updated event"
    }
