"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedGetExternalProcessInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetExternalProcessInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetExternalProcessInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetExternalProcessInformations
    target = ExternalProcessTarget()
    mothers = (FailedGetProcessInformations, ExternalProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "externalProcessAccessError",
        "event": "failed get external process informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get external process informations error",
        "classDescription": "class contained all basic information/functinality of a failed get external process informations error"
    }
