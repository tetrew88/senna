"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.programmedTaskManagerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerMetadataError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassMetadataError, ProgrammedTaskManagerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskManagerMetadataError",
        "event": "programmed task manager metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager metadata error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager metadata error of the core"
    }
