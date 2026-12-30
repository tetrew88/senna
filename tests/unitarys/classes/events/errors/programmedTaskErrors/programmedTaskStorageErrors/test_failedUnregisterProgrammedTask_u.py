"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedUnregisterProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskStorageError",
        "event": "failed unregister programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed unregister programmed task error"
    }
