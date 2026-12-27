"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassExtraDataUpdated
    target = MainClassTarget()
    mothers = (ClassMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "classMetadataEvent",
        "event": "class extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class extra data updated event",
        "classDescription": "class contained all basic information/functinality of a class extra data updated event"
    }
