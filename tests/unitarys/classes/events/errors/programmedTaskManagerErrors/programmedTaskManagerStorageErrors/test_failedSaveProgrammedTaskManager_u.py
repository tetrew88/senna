"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.failedSaveProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskManagerStorageError",
        "event": "failed save programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed save programmed task manager error"
    }
