"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.failedCheckProtocolDeviceEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProtocolDeviceEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolDeviceEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProtocolDeviceEquality
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolDeviceComparisonError",
        "event": "failed check protocol device equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol device equality error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol device equality error"
    }