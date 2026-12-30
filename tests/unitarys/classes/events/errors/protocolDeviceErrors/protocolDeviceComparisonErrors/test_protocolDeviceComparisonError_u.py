"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.protocolDeviceComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDeviceComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProtocolDeviceComparisonError
    target = ProtocolDeviceTarget()
    mothers = (ClassComparisonError, ProtocolDeviceError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolDeviceComparisonError",
        "event": "protocol device comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol device comparison error",
        "classDescription": "class contained all basic information/functinality of all protocol device comparison error of the core"
    }