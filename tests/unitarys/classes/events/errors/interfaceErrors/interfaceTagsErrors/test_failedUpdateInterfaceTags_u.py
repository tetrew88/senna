"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.failedUpdateInterfaceTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceTags
    target = InterfaceTarget()
    mothers = (InterfaceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "interfaceTagsError",
        "event": "failed update interface tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface tags error",
        "classDescription": "class contained all basic information/functinality of a failed update interface tags error"
    }
