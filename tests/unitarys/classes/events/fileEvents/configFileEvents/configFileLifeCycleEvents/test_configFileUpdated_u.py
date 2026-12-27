"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileUpdated
    target = ConfigFileTarget()
    mothers = (FileUpdated, ConfigFileLifeCycleEvent)
    defaultValues = {
        "eventType": "configFileLifeCycleEvent",
        "event": "config file updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file updated event",
        "classDescription": "class contained all basic information/functinality of a config file updated event"
    }
