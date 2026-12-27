"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedInspectSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSennaHost
    target = SennaHostTarget()
    mothers = (FailedInspectHost, SennaHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "sennaHostAccessError",
        "event": "failed inspect senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect senna host error",
        "classDescription": "class contained all basic information/functinality of a failed inspect senna host error"
    }
