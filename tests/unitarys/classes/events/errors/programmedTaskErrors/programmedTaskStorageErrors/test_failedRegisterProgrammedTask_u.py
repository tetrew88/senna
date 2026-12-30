"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedRegisterProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskStorageError",
        "event": "failed register programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed register programmed task error"
    }
