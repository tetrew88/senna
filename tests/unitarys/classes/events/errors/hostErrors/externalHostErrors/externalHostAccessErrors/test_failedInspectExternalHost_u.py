"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedInspectExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectExternalHost
    target = ExternalHostTarget()
    mothers = (FailedInspectHost, ExternalHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "externalHostAccessError",
        "event": "failed inspect external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect external host error",
        "classDescription": "class contained all basic information/functinality of a failed inspect external host error"
    }
