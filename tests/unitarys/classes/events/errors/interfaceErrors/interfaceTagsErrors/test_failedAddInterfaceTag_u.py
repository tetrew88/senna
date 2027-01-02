"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedAddInterfaceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddInterfaceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddInterfaceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddInterfaceTag
    target = InterfaceTarget()
    mothers = (InterfaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "interfaceTagsError",
        "event": "failed add interface tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add interface tag error",
        "classDescription": "class contained all basic information/functinality of a failed add interface tag error"
    }
