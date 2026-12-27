"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_toolChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ToolChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ToolChecksumVerified
    target = ToolTarget()
    mothers = (ToolAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "toolAccessEvent",
        "event": "tool checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool checksum verified event",
        "classDescription": "class contained all basic information/functinality of a tool checksum verified event"
    }
