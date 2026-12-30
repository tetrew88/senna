"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedSaveProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedSaveMonitor, ProgrammedTaskMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "programmedTaskMonitorStorageError",
        "event": "failed save programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save programmed task monitor error"
    }
