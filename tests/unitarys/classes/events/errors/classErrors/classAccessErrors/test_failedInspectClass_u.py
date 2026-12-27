"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedInspectClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectClass
    target = MainClassTarget()
    mothers = (ClassAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "classAccessError",
        "event": "failed inspect class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect class error",
        "classDescription": "class contained all basic information/functinality of a failed inspect class error"
    }
