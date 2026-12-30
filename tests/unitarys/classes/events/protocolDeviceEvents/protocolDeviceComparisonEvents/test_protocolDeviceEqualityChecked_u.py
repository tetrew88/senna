"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDeviceEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProtocolDeviceEqualityChecked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolDeviceComparisonEvent",
        "event": "protocol device equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device equality checked event",
        "classDescription": "class contained all basic information/functinality of a protocol device equality checked event"
    }