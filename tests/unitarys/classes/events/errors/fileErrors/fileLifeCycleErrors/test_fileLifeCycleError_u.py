"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileLifeCycleError
    target = FileTarget()
    mothers = (ClassLifeCycleError, FileError)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of file life cycle error",
        "classDescription": "class contained all basic information/functinality of all file life cycle error of the core"
    }
