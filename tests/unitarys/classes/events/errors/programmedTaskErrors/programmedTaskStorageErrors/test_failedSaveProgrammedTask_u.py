"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedSaveProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskStorageError",
        "event": "failed save programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed save programmed task error"
    }
