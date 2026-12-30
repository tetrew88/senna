"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedLoadProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskStorageError",
        "event": "failed load programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed load programmed task error"
    }
