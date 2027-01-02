"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedRemoveInterfaceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveInterfaceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveInterfaceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveInterfaceTag
    target = InterfaceTarget()
    mothers = (InterfaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "interfaceTagsError",
        "event": "failed remove interface tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove interface tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove interface tag error"
    }
