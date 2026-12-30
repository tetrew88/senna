"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.programmedTaskMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMetadataError
    target = ProgrammedTaskTarget()
    mothers = (ClassMetadataError, ProgrammedTaskError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskMetadataError",
        "event": "programmed task metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task metadata error",
        "classDescription": "class contained all basic information/functinality of all programmed task metadata error of the core"
    }
