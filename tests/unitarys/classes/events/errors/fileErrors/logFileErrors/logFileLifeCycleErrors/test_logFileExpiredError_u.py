"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileExpiredError
    target = LogFileTarget()
    mothers = (FileExpiredError, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "log file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of log file expired error",
        "classDescription": "class contained all basic information/functinality of a log file expired error"
    }
