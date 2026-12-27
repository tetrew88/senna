"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_classDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassDescriptionUpdated
    target = MainClassTarget()
    mothers = (ClassMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "classMetadataEvent",
        "event": "class description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class description updated event",
        "classDescription": "class contained all basic information/functinality of a class description updated event"
    }
