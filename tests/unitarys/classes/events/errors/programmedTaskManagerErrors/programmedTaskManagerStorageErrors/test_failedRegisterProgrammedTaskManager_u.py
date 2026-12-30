"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedRegisterProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskManagerStorageError",
        "event": "failed register programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed register programmed task manager error"
    }
