"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_jsonConfigFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = JsonConfigFileCloned
    target = JsonConfigFileTarget()
    mothers = (JsonFileCloned, ConfigFileCloned, JsonConfigFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "jsonConfigFileLifeCycleEvent",
        "event": "json config file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file cloned event",
        "classDescription": "class contained all basic information/functinality of a json config file cloned event"
    }
