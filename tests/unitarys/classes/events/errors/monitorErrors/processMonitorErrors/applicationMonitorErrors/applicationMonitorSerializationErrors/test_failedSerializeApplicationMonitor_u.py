"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedSerializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedSerializeProcessMonitor, ApplicationMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationError",
        "event": "failed serialize application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize application monitor error"
    }
