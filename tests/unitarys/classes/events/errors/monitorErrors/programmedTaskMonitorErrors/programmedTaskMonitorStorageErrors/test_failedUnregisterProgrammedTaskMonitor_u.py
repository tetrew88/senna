"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedUnregisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUnregisterMonitor, ProgrammedTaskMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "programmedTaskMonitorStorageError",
        "event": "failed unregister programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister programmed task monitor error"
    }
