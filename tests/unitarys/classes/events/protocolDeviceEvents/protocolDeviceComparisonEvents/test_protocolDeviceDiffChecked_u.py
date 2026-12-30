"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceComparisonEvents.protocolDeviceDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDeviceDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProtocolDeviceDiffChecked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolDeviceComparisonEvent",
        "event": "protocol device diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device diff checked event",
        "classDescription": "class contained all basic information/functinality of a protocol device diff checked event"
    }