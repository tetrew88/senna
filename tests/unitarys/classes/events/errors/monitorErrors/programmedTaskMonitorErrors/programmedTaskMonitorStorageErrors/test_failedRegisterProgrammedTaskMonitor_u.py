"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.failedRegisterProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedRegisterMonitor, ProgrammedTaskMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "programmedTaskMonitorStorageError",
        "event": "failed register programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register programmed task monitor error"
    }
