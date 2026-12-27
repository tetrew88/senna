"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.processorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorStorageError
    target = ProcessorTarget()
    mothers = (SystemComponentStorageError, ProcessorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processorStorageError",
        "event": "processor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of processor storage error",
        "classDescription": "class contained all basic information/functinality of a processor storage error"
    }
