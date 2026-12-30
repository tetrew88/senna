"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedUnregisterProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskManagerStorageError",
        "event": "failed unregister programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed unregister programmed task manager error"
    }
