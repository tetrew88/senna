"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileLifeCycleError
    target = LogFileTarget()
    mothers = (FileLifeCycleError, LogFileError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "log file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file life cycle error",
        "classDescription": "class contained all basic information/functinality of all log file life cycle error of the core"
    }
