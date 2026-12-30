"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedLoadProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskManagerStorageError",
        "event": "failed load programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed load programmed task manager error"
    }
