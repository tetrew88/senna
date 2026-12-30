"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedCheckProtocolDeviceConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolDeviceConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolDeviceConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolDeviceConformity
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateError",
        "event": "failed check protocol device conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol device conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol device conformity error"
    }