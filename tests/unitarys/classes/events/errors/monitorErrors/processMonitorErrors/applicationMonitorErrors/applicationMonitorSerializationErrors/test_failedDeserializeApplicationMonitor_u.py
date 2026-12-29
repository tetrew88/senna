"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedDeserializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedDeserializeProcessMonitor, ApplicationMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationError",
        "event": "failed deserialize application monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize application monitor error"
    }
