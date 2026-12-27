"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileLifeCycleError
    target = JsonLogFileTarget()
    mothers = (JsonFileLifeCycleError, LogFileLifeCycleError, JsonLogFileError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "json log file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file life cycle error",
        "classDescription": "class contained all basic information/functinality of all json log file life cycle error of the core"
    }
