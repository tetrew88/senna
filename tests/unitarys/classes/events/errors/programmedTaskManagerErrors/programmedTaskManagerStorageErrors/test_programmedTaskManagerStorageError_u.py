"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.programmedTaskManagerStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStorageError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassStorageError, ProgrammedTaskManagerError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskManagerStorageError",
        "event": "programmed task manager storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager storage error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager storage error of the core"
    }
