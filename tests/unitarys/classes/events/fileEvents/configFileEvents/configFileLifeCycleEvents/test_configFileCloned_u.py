"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_configFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ConfigFileCloned
    target = ConfigFileTarget()
    mothers = (FileCloned, ConfigFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "configFileLifeCycleEvent",
        "event": "config file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file cloned event",
        "classDescription": "class contained all basic information/functinality of a config file cloned event"
    }
