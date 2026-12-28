"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedGetSennaProcessInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSennaProcessInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSennaProcessInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSennaProcessInformations
    target = SennaProcessTarget()
    mothers = (FailedGetProcessInformations, SennaProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "sennaProcessAccessError",
        "event": "failed get senna process informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get senna process informations error",
        "classDescription": "class contained all basic information/functinality of a failed get senna process informations error"
    }
