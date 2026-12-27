"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileExpiredError
    target = FileTarget()
    mothers = (FileLifeCycleError,)
    defaultValues = {
        "eventType": "fileLifeCycleError",
        "event": "file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of file expired error",
        "classDescription": "class contained all basic information/functinality of a file expired error"
    }
