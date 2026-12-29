"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorAttributeNotConform
    target = UserMonitorTarget()
    mothers = (MonitorAttributeNotConform, UserMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "userMonitorError",
        "event": "user monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of user monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a user monitor attribute not conform error"
    }
