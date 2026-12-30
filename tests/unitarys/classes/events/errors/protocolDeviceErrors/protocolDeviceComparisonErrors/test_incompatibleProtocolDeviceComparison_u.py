"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.incompatibleProtocolDeviceComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProtocolDeviceComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProtocolDeviceComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProtocolDeviceComparison
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolDeviceComparisonError",
        "event": "incompatible protocol device comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible protocol device comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible protocol device comparison error"
    }