"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorAccessError
    target = ProcessorTarget()
    mothers = (SystemComponentAccessError, ProcessorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processorAccessError",
        "event": "processor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of processor access error",
        "classDescription": "class contained all basic information/functinality of a processor access error"
    }
