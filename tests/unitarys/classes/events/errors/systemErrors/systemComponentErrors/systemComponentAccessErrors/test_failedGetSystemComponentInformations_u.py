"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedGetSystemComponentInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSystemComponentInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSystemComponentInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSystemComponentInformations
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemComponentAccessError",
        "event": "failed get system component informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get system component informations error",
        "classDescription": "class contained all basic information/functinality of a failed get system component informations error"
    }
