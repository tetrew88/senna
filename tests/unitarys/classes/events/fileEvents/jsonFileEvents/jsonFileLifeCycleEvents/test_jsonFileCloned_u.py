"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_jsonFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the JsonFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = JsonFileCloned
    target = JsonFileTarget()
    mothers = (FileCloned, JsonFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "jsonFileLifeCycleEvent",
        "event": "json file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file cloned event",
        "classDescription": "class contained all basic information/functinality of a json file cloned event"
    }
