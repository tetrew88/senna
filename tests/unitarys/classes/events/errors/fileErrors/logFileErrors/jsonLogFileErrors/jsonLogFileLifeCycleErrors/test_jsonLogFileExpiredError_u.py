"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.jsonLogFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileExpiredError
    target = JsonLogFileTarget()
    mothers = (JsonFileExpiredError, LogFileExpiredError, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "json log file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of json log file expired error",
        "classDescription": "class contained all basic information/functinality of a json log file expired error"
    }
