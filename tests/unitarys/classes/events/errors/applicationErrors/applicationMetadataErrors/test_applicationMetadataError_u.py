"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.applicationMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMetadataError
    target = ApplicationTarget()
    mothers = (ClassMetadataError, ApplicationError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "applicationMetadataError",
        "event": "application metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application metadata error",
        "classDescription": "class contained all basic information/functinality of all application metadata error of the core"
    }
