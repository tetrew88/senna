"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileRead
    target = ConfigFileTarget()
    mothers = (FileRead, ConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "configFileAccessEvent",
        "event": "config file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file read event",
        "classDescription": "class contained all basic information/functinality of a config file read event"
    }
