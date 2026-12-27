"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedSaveProcessor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProcessor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProcessor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProcessor
    target = ProcessorTarget()
    mothers = (FailedSaveSystemComponent, ProcessorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "processorStorageError",
        "event": "failed save processor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save processor error",
        "classDescription": "class contained all basic information/functinality of a failed save processor error"
    }
