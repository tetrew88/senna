"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostStateError
    target = ExternalHostTarget()
    mothers = (HostStateError, ExternalHostError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateError",
        "event": "external host state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host state error",
        "classDescription": "class contained all basic information/functinality of all external host state error of the core"
    }
