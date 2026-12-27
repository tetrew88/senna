"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileCreated
    target = ConfigFileTarget()
    mothers = (FileCreated, ConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "configFileLifeCycleEvent",
        "event": "config file created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file created event",
        "classDescription": "class contained all basic information/functinality of a config file created event"
    }
