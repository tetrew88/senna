"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedLoadProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedLoadMonitor, ProgrammedTaskMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "programmedTaskMonitorStorageError",
        "event": "failed load programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load programmed task monitor error"
    }
