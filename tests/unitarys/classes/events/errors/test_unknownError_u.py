"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.unknownError import *
from tests.commons.commonEventTests_u import *

class Test_unknownError_u(CommonEventTests_u, unittest.TestCase):
    """
        testing class of the UnknownError

            heritage:
                CommonEventTests_u
    """

    eventClass = UnknownError
    mothers = (UnknownEvent, Error)
    defaultValues = {
        "eventType": "unknownError",
        "event": "unknown error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of unknown error",
        "classDescription": "class contained all basic information/functinality of an unknown error"
    }
