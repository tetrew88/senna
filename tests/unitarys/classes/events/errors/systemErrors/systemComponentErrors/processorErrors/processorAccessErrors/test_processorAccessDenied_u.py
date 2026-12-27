"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorAccessDenied
    target = ProcessorTarget()
    mothers = (SystemComponentAccessDenied, ProcessorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processorAccessError",
        "event": "processor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of processor access denied error",
        "classDescription": "class contained all basic information/functinality of a processor access denied error"
    }
