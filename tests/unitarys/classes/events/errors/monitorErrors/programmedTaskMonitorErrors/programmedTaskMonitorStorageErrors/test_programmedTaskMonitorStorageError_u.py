"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.programmedTaskMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStorageError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStorageError, ProgrammedTaskMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "programmedTaskMonitorStorageError",
        "event": "programmed task monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor storage error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor storage error"
    }
