"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileContentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileContentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileContentUpdated
    target = ConfigFileTarget()
    mothers = (ConfigFileWriteEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "configFileWriteEvent",
        "event": "config file content updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file content updated event",
        "classDescription": "class contained all basic information/functinality of a config file content updated event"
    }
