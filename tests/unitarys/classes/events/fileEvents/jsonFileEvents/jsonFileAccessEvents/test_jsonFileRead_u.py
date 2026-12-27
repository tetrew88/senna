"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileRead
    target = JsonFileTarget()
    mothers = (FileRead, JsonFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonFileAccessEvent",
        "event": "json file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file read event",
        "classDescription": "class contained all basic information/functinality of a json file read event"
    }
