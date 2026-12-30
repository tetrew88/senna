"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.programmedTaskStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStorageError
    target = ProgrammedTaskTarget()
    mothers = (ClassStorageError, ProgrammedTaskError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskStorageError",
        "event": "programmed task storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task storage error",
        "classDescription": "class contained all basic information/functinality of all programmed task storage error of the core"
    }
